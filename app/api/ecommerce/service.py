from datetime import datetime
from fastapi import HTTPException # type: ignore
from api.ecommerce.model import *
from sqlalchemy import or_
from sqlalchemy.orm import joinedload
from fastapi.encoders import jsonable_encoder
from api.admin.model import *


# ----------------------------------- Product API -----------------------------------

def create_product_service(db, request, dependencies):
    check_product = db.query(Product).filter(Product.product_name == request.product_name).first()
    if check_product:
        raise HTTPException(status_code=400, detail={"message": "Product already exists.", "success": False})

    def create_variant(variant_request):

        tax = variant_request.tax
        discount = variant_request.discount
        actual_price = variant_request.actual_price
        product_price = round((actual_price * (1 - discount/100)) * (1 + tax/100), 2)

        return ProductVariant(
            product_id=new_product.id,
            variant_name=variant_request.variant_name,
            actual_price=variant_request.actual_price,
            product_price=product_price,
            tax=variant_request.tax,
            discount=variant_request.discount,
            total_stock=variant_request.total_stock,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            created_by=dependencies["user_id"],
            updated_by=dependencies["user_id"]
        )

    # try:
    with db.begin_nested():
        new_product = Product(
            product_name=request.product_name,
            description=request.description,
            is_active=True,
            is_delete=False,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            created_by=dependencies["user_id"],
            updated_by=dependencies["user_id"],
        )
        db.add(new_product)
        db.flush()  

        variants_data = list(
            map(
                lambda variant_request: create_variant(variant_request),
                request.variants or [] 
            )
        )
        
        db.add_all(variants_data)
    get_variants = variants_data

    db.commit()
    db.refresh(new_product)
    data = {
        "product_details": new_product,
        "variant_details": get_variants
    }
    return data


def update_product_service(product_id, db, request, user_id):
    existing_product = db.query(Product).filter(Product.id == product_id).first()
    if not existing_product:
        raise HTTPException(status_code=404, detail={"message": "Product not found.", "success": False})
    
    with db.begin_nested():
        existing_product.product_name = request.product_name or existing_product.product_name
        existing_product.description = request.description or existing_product.description
        existing_product.updated_at = datetime.now()
        existing_product.updated_by = user_id
        db.add(existing_product)

        db.query(ProductVariant).filter(ProductVariant.product_id == product_id).delete()

        new_variants = []
        for variant in request.variants:
            tax = variant.tax or 0.0
            discount = variant.discount or 0.0
            actual_price = variant.actual_price or 0.0
            product_price = round((actual_price * (1 - discount/100)) * (1 + tax/100), 2)

            new_variant = ProductVariant(
                product_id=product_id,
                variant_name=variant.variant_name,
                actual_price=actual_price,
                product_price=product_price,
                tax=tax,
                discount=discount,
                total_stock=variant.total_stock or 0,
                created_at=datetime.now(),
                updated_at=datetime.now(),
                created_by=user_id,
                updated_by=user_id
            )
            db.add(new_variant)
            new_variants.append(new_variant)

    db.commit()
    db.refresh(existing_product)

    return {
        "product_details": existing_product,
        "variants": new_variants
    }


    # except Exception as e:
    #     db.rollback()
    #     raise HTTPException(
    #         status_code=500,
    #         detail={"message": "An error occurred while updating the product.", "error": str(e)}
    #     )

def get_all_product_service(db, search, page, limit, dependencies):
    query = []
    if search is not None:
        query.append(or_(Product.product_name.ilike(f"%{search}%"), ProductVariant.variant_name.ilike(f"%{search}%")))

    if dependencies["is_superuser"]:
        products_query = (
            db.query(Product)
            .options(
                joinedload(Product.variants),  
            )
            .filter(*query)
            .order_by(Product.updated_at.desc())
        )
    else:
        products_query = (
            db.query(Product)
            .options(
                joinedload(Product.variants),  
            )
            .filter(*query, Product.is_active == True, Product.is_delete == False)
            .order_by(Product.updated_at.desc())
        )

    total_records = products_query.count()
    total_pages = (total_records - 1) // limit + 1
    paginated_query = products_query.offset((page - 1) * limit).limit(limit).all()
    data = []
    for row in paginated_query:
        product_data = {key: value for key, value in row.__dict__.items() if not key.startswith("_")}

        data.append(product_data)
 

    return  {
        "total_records": total_records,
        "total_pages": total_pages,
        "page": page,
        "limit": limit,
        "data": data
    }


