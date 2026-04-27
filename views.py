from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from mongo_client import get_collection
from datetime import datetime


# ─── Constants ────────────────────────────────────────────────────────────────

CATEGORIES = [
    ('agriculture', 'Agriculture'),
    ('education', 'Education'),
    ('health', 'Health'),
    ('housing', 'Housing'),
    ('women', 'Women & Child'),
    ('sc_st', 'SC / ST'),
    ('disability', 'Disability'),
    ('business', 'Business / MSME'),
    ('senior_citizen', 'Senior Citizen'),
    ('general', 'General'),
]

OCCUPATIONS = [
    ('farmer', 'Farmer'),
    ('student', 'Student'),
    ('salaried', 'Salaried Employee'),
    ('self_employed', 'Self Employed'),
    ('daily_wage', 'Daily Wage Worker'),
    ('unemployed', 'Unemployed'),
    ('business_owner', 'Business Owner'),
    ('homemaker', 'Homemaker'),
]

STATES = [
    'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
    'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka',
    'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram',
    'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu',
    'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal',
    'Delhi', 'Jammu & Kashmir', 'Ladakh', 'Puducherry',
]


# ─── Eligibility Matching ─────────────────────────────────────────────────────

def match_schemes(age: int, occupation: str, income: int, category: str, location: str):
    """
    Query MongoDB for schemes that match the user's profile.

    A scheme is eligible if:
    - User age is within [min_age, max_age]
    - User occupation matches scheme occupations (or scheme accepts 'all')
    - User income is within scheme's max_income (or scheme has no income limit)
    - User's state matches scheme locations (or scheme is 'all' / 'central')
    - User's category matches scheme's target category (or scheme is 'all')
    """
    collection = get_collection('schemes')

    query = {
        '$and': [
            {'eligibility.min_age': {'$lte': age}},
            {'eligibility.max_age': {'$gte': age}},
            {
                '$or': [
                    {'eligibility.occupations': 'all'},
                    {'eligibility.occupations': occupation},
                ]
            },
            {
                '$or': [
                    {'eligibility.max_income': {'$gte': income}},
                    {'eligibility.max_income': 0},   # 0 means no income limit
                ]
            },
            {
                '$or': [
                    {'eligibility.locations': 'all'},
                    {'eligibility.locations': 'central'},
                    {'eligibility.locations': location},
                ]
            },
            {
                '$or': [
                    {'eligibility.categories': 'all'},
                    {'eligibility.categories': category},
                ]
            },
        ]
    }

    schemes = list(collection.find(query, {'_id': 0}))
    return schemes


def log_user_query(user_id: str, form_data: dict, result_count: int):
    """Optionally store user queries for analytics."""
    collection = get_collection('user_queries')
    collection.insert_one({
        'user_id': user_id,
        'query': form_data,
        'result_count': result_count,
        'timestamp': datetime.utcnow(),
    })


# ─── Views ────────────────────────────────────────────────────────────────────

def index(request):
    """Render the eligibility form."""
    context = {
        'categories': CATEGORIES,
        'occupations': OCCUPATIONS,
        'states': STATES,
    }
    return render(request, 'index.html', context)


@require_http_methods(['POST'])
def check_eligibility(request):
    """
    Process the submitted form, run eligibility matching,
    and render the results page.
    """
    # ── Parse form inputs ──────────────────────────────────────────────────
    try:
        age = int(request.POST.get('age', 0))
    except ValueError:
        age = 0

    try:
        income = int(request.POST.get('income', 0))
    except ValueError:
        income = 0

    occupation = request.POST.get('occupation', '').strip()
    category   = request.POST.get('category', '').strip()
    location   = request.POST.get('location', '').strip()
    user_id    = request.POST.get('user_id', '').strip()

    form_data = {
        'age': age,
        'occupation': occupation,
        'income': income,
        'category': category,
        'location': location,
    }

    # ── Run matching ───────────────────────────────────────────────────────
    schemes = match_schemes(age, occupation, income, category, location)

    # ── Log query (optional) ───────────────────────────────────────────────
    try:
        log_user_query(user_id, form_data, len(schemes))
    except Exception:
        pass  # Analytics failure should not break the main flow

    # ── Render results ─────────────────────────────────────────────────────
    context = {
        'schemes': schemes,
        'form_data': form_data,
        'user_id': user_id,
        'total': len(schemes),
        'category_display': dict(CATEGORIES).get(category, category),
        'occupation_display': dict(OCCUPATIONS).get(occupation, occupation),
        'categories': dict(CATEGORIES),
        'occupations': dict(OCCUPATIONS),
    }
    return render(request, 'results.html', context)
