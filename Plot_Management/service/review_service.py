from dao.review_dao import add_review
def create_review(customer_id, property_id, rating, comment):
    if rating < 1 or rating > 5:
        return "Rating must be between 1 and 5"
    if comment == "":
        return "Review comment cannot be empty"
    review_id = add_review(customer_id, property_id, rating, comment)
    return review_id
