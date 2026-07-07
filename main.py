from fastapi import FastAPI, Depends, HTTPException
from database import engine, Base, get_db
from sqlalchemy import create_engine, Column, Integer
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from models import OrderModel
import service as sv

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/orders/{order_id}")
def get_order_detail_func(order_id: int, db: Session = Depends(get_db)):

    result = sv.get_products(db=db, order_id=order_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sản phẩm"
        )

    return {
        "message": "Lấy dữ liệu thành công",
        "data": result
    }
# STTPhương thức truy vấn hiện tạiTình huống gây lỗi (Edge Case)Phương thức thay thế an toàn hơn1.one()Khi order_id = 999 không tồn tại dưới cơ sở dữ liệu MySQL, phương thức này sẽ quăng ra ngoại lệ sqlalchemy.exc.NoResultFound, khiến API bị crash và trả về lỗi hệ thống HTTP 500 thay vì HTTP 404.Dùng phương thức .first() hoặc .one_or_none(). Hai phương thức này sẽ trả về giá trị None an toàn nếu không tìm thấy dữ liệu, giúp ta chủ động dùng câu lệnh if order is None: để bẫy lỗi.