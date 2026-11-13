from app import  models,schemas,oauth
from fastapi import FastAPI, HTTPException, Response, status,Depends,APIRouter
from  sqlalchemy.orm import Session
from ..database import get_db
from typing import Optional,List

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
    )

@router.get("", response_model=List[schemas.post])
def read_post(db: Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user),Limit: int = 10):

    post=db.query(models.post).limit(Limit).all()
    return post



@router.post("",response_model=schemas.post,status_code=status.HTTP_201_CREATED  )
def create_post(post: schemas.postcreate,db: Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):
    new_post=models.post(owner_id=current_user,**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    # cursor.execute("""INSERT INTO post ("title", content, published) VALUES (%s, %s, %s) RETURNING * """, (post.title, post.content, post.published))
    # new_post=cursor.fetchone()
    # conn.commit()
    return new_post



# need to post that is title and content

@router.get("/{id}", response_model=schemas.post)
def get_post(id: int, db: Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):

    # cursor.execute("""SELECT * FROM post WHERE id = %s""", (str(id),))
    # test_post=cursor.fetchone()
    new_post=db.query(models.post).filter(models.post.id==id).first()
    if not new_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} was not found")
    return new_post

@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int,db: Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):
    delete_post=db.query(models.post).filter(models.post.id==id)
    if delete_post.first()==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    if delete_post.first().owner_id != current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
    delete_post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.put("/{id}", response_model=schemas.post)
def update_post(id: int, updated_post: schemas.postcreate,db: Session = Depends(get_db),current_user: int = Depends(oauth.get_current_user)):
    post_query=db.query(models.post).filter(models.post.id==id)
    post=post_query.first()

    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id: {id} does not exist")
    if post.owner_id != current_user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
    post_query.update(updated_post.dict(),synchronize_session=False)
    db.commit()
    return post_query.first()