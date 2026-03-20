"""Models initialization"""
from .user import User
from .reader import Reader
from .specialty import Specialty
from .book_title import BookTitle
from .book_copy import BookCopy
from .borrow_record import BorrowRecord

__all__ = ['User', 'Reader', 'Specialty', 'BookTitle', 'BookCopy', 'BorrowRecord']
