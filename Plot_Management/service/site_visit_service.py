from dao.site_visit_dao import get_customer_site_visits
def fetch_customer_site_visits(customer_id):
    visits = get_customer_site_visits(customer_id)
    return visits
