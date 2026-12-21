import logging
import random
import secrets
from datetime import datetime, timedelta

# AGENTIC_SDLC_WIN_RUNTIME: restore the Windows runtime environment when tests launch Python with a minimal PATH.
import os as _agentic_os
import sys as _agentic_sys

if _agentic_sys.platform.startswith("win"):
    _agentic_root = _agentic_os.environ.get("SystemRoot") or _agentic_os.environ.get("WINDIR") or r"C:\Windows"
    _agentic_os.environ.setdefault("SystemRoot", _agentic_root)
    _agentic_os.environ.setdefault("WINDIR", _agentic_root)
    _agentic_path = _agentic_os.environ.get("PATH", "")
    _agentic_extra = []
    for _agentic_candidate in (_agentic_root, _agentic_os.path.join(_agentic_root, "System32")):
        if _agentic_candidate and _agentic_candidate not in _agentic_path:
            _agentic_extra.append(_agentic_candidate)
    if _agentic_extra:
        _agentic_os.environ["PATH"] = _agentic_path + (";" if _agentic_path else "") + ";".join(_agentic_extra)

from sqlalchemy.orm import Session

from app.database import SessionLocal, engine, Base
from app.models import (
    User,
    RefreshToken,
    PasswordResetToken,
    Cluster,
    Location,
    Unit,
    Specialty,
    Doctor,
    Service,
    Package,
    Blog,
    Video,
    HealthTip,
    Demographic,
    Consent,
    Preference,
    Appointment,
    Booking,
    SearchHistory,
    ClickstreamEvent,
    HealthRecord,
    EngagementEvent,
    Persona,
    Recommendation,
    AudienceCohort,
    Notification,
)

logger = logging.getLogger(__name__)

# Fixed seed for reproducible sample data
SEED = 42


def generate_unique_customer_id() -> str:
    """Generate a unique customer identifier."""
    return secrets.token_urlsafe(16)


def seed_clusters(db: Session) -> dict:
    """Seed sample Fortis location clusters."""
    if db.query(Cluster.id).first() is not None:
        logger.debug("Clusters already seeded, skipping.")
        return {}
    
    clusters_data = [
        {"name": "Delhi NCR"},
        {"name": "Mumbai Metropolitan"},
        {"name": "Bangalore Tech Corridor"},
        {"name": "Chennai Health Hub"},
        {"name": "Kolkata Eastern Gateway"},
    ]
    
    clusters = []
    for data in clusters_data:
        cluster = Cluster(name=data["name"], is_sample=True)
        db.add(cluster)
        clusters.append(cluster)
    
    db.commit()
    for c in clusters:
        db.refresh(c)
    
    logger.info(f"Seeded {len(clusters)} clusters.")
    return {c.name: c.id for c in clusters}


def seed_locations(db: Session) -> dict:
    """Seed sample geographic locations."""
    if db.query(Location.id).first() is not None:
        logger.debug("Locations already seeded, skipping.")
        return {}
    
    locations_data = [
        {"name": "Fortis Memorial Research Institute", "city": "Gurugram", "state": "Haryana", "latitude": 28.4595, "longitude": 77.0266},
        {"name": "Fortis Escorts Heart Institute", "city": "New Delhi", "state": "Delhi", "latitude": 28.6139, "longitude": 77.2090},
        {"name": "Fortis Hospital Noida", "city": "Noida", "state": "Uttar Pradesh", "latitude": 28.5355, "longitude": 77.3910},
        {"name": "Fortis Hospital Mumbai", "city": "Mumbai", "state": "Maharashtra", "latitude": 19.0760, "longitude": 72.8777},
        {"name": "Fortis Hospital Bangalore", "city": "Bangalore", "state": "Karnataka", "latitude": 12.9716, "longitude": 77.5946},
        {"name": "Fortis Hospital Chennai", "city": "Chennai", "state": "Tamil Nadu", "latitude": 13.0827, "longitude": 80.2707},
        {"name": "Fortis Hospital Kolkata", "city": "Kolkata", "state": "West Bengal", "latitude": 22.5726, "longitude": 88.3639},
        {"name": "Fortis Hospital Hyderabad", "city": "Hyderabad", "state": "Telangana", "latitude": 17.3850, "longitude": 78.4867},
    ]
    
    locations = []
    for data in locations_data:
        location = Location(
            name=data["name"],
            city=data["city"],
            state=data["state"],
            country="India",
            latitude=data.get("latitude"),
            longitude=data.get("longitude"),
            is_sample=True,
        )
        db.add(location)
        locations.append(location)
    
    db.commit()
    for l in locations:
        db.refresh(l)
    
    logger.info(f"Seeded {len(locations)} locations.")
    return {l.name: l.id for l in locations}


def seed_units(db: Session, clusters: dict, locations: dict) -> dict:
    """Seed sample hospital units."""
    if db.query(Unit.id).first() is not None:
        logger.debug("Units already seeded, skipping.")
        return {}
    
    rng = random.Random(SEED)
    location_list = list(locations.values())
    cluster_list = list(clusters.values())
    
    units_data = [
        {"name": "FMRI Main", "location_key": "Fortis Memorial Research Institute", "cluster_key": "Delhi NCR"},
        {"name": "Escorts Cardiac", "location_key": "Fortis Escorts Heart Institute", "cluster_key": "Delhi NCR"},
        {"name": "Noida General", "location_key": "Fortis Hospital Noida", "cluster_key": "Delhi NCR"},
        {"name": "Mumbai Central", "location_key": "Fortis Hospital Mumbai", "cluster_key": "Mumbai Metropolitan"},
        {"name": "Bangalore Tech Park", "location_key": "Fortis Hospital Bangalore", "cluster_key": "Bangalore Tech Corridor"},
        {"name": "Chennai Heart Center", "location_key": "Fortis Hospital Chennai", "cluster_key": "Chennai Health Hub"},
        {"name": "Kolkata East", "location_key": "Fortis Hospital Kolkata", "cluster_key": "Kolkata Eastern Gateway"},
        {"name": "Hyderabad Tech", "location_key": "Fortis Hospital Hyderabad", "cluster_key": "Bangalore Tech Corridor"},
    ]
    
    units = []
    for data in units_data:
        unit = Unit(
            name=data["name"],
            location_id=locations.get(data["location_key"], location_list[0]),
            cluster_id=clusters.get(data["cluster_key"], cluster_list[0]),
            is_sample=True,
        )
        db.add(unit)
        units.append(unit)
    
    db.commit()
    for u in units:
        db.refresh(u)
    
    logger.info(f"Seeded {len(units)} units.")
    return {u.name: u.id for u in units}


def seed_specialties(db: Session) -> dict:
    """Seed sample specialties and departments."""
    if db.query(Specialty.id).first() is not None:
        logger.debug("Specialties already seeded, skipping.")
        return {}
    
    specialties_data = [
        {"name": "Cardiology", "synonyms": ["heart", "cardiac", "cardiovascular", "heart pain", "chest pain"]},
        {"name": "Neurology", "synonyms": ["brain", "neuro", "headache", "migraine", "stroke"]},
        {"name": "Orthopedics", "synonyms": ["bone", "joint", "spine", "knee", "hip", "fracture"]},
        {"name": "Gastroenterology", "synonyms": ["stomach", "digestive", "gastro", "liver", "intestine"]},
        {"name": "Endocrinology", "synonyms": ["diabetes", "hormone", "thyroid", "endocrine"]},
        {"name": "Nephrology", "synonyms": ["kidney", "renal", "dialysis"]},
        {"name": "Oncology", "synonyms": ["cancer", "tumor", "chemotherapy", "oncologist"]},
        {"name": "Pediatrics", "synonyms": ["children", "kids", "child", "baby", "infant"]},
        {"name": "Obstetrics and Gynecology", "synonyms": ["pregnancy", "women", "maternity", "gynecology", "obstetrics"]},
        {"name": "Dermatology", "synonyms": ["skin", "acne", "rash", "eczema", "dermatologist"]},
        {"name": "Ophthalmology", "synonyms": ["eye", "vision", "lasik", "cataract"]},
        {"name": "ENT", "synonyms": ["ear", "nose", "throat", "otolaryngology", "sinus"]},
        {"name": "Psychiatry", "synonyms": ["mental", "depression", "anxiety", "psychiatrist", "psychology"]},
        {"name": "Pulmonology", "synonyms": ["lung", "respiratory", "asthma", "breathing", "copd"]},
        {"name": "Urology", "synonyms": ["urine", "urinary", "prostate", "bladder"]},
        {"name": "General Medicine", "synonyms": ["general", "physician", "internal medicine", "gp"]},
    ]
    
    specialties = []
    for data in specialties_data:
        specialty = Specialty(
            name=data["name"],
            synonyms=data["synonyms"],
            is_sample=True,
        )
        db.add(specialty)
        specialties.append(specialty)
    
    db.commit()
    for s in specialties:
        db.refresh(s)
    
    logger.info(f"Seeded {len(specialties)} specialties.")
    return {s.name: s.id for s in specialties}


def seed_doctors(db: Session, units: dict, specialties: dict) -> dict:
    """Seed sample doctor profiles."""
    if db.query(Doctor.id).first() is not None:
        logger.debug("Doctors already seeded, skipping.")
        return {}
    
    rng = random.Random(SEED)
    unit_ids = list(units.values())
    specialty_ids = list(specialties.values())
    
    first_names = ["Rajesh", "Priya", "Amit", "Sunita", "Vikram", "Anita", "Sanjay", "Meera", "Rahul", "Deepa", "Arun", "Kavita", "Suresh", "Neha", "Prakash"]
    last_names = ["Sharma", "Patel", "Singh", "Gupta", "Kumar", "Reddy", "Joshi", "Mehta", "Verma", "Malhotra", "Chopra", "Bhatia", "Kapoor", "Saxena", "Agarwal"]
    designations = ["Senior Consultant", "Consultant", "Specialist", "Associate Consultant", "Visiting Consultant"]
    
    doctors = []
    for i in range(30):
        first_name = rng.choice(first_names)
        last_name = rng.choice(last_names)
        name = f"Dr. {first_name} {last_name}"
        designation = rng.choice(designations)
        unit_id = rng.choice(unit_ids)
        specialty_id = rng.choice(specialty_ids)
        
        doctor = Doctor(
            name=name,
            specialty_id=specialty_id,
            unit_id=unit_id,
            designation=designation,
            search_terms=[first_name.lower(), last_name.lower(), designation.lower()],
            online_consultation=rng.choice([True, False]),
            is_sample=True,
        )
        db.add(doctor)
        doctors.append(doctor)
    
    db.commit()
    for d in doctors:
        db.refresh(d)
    
    logger.info(f"Seeded {len(doctors)} doctors.")
    return {d.id: d for d in doctors}


def seed_services(db: Session, units: dict, specialties: dict) -> dict:
    """Seed sample healthcare services."""
    if db.query(Service.id).first() is not None:
        logger.debug("Services already seeded, skipping.")
        return {}
    
    rng = random.Random(SEED)
    unit_ids = list(units.values())
    specialty_ids = list(specialties.values())
    
    services_data = [
        {"name": "ECG Test", "description": "Electrocardiogram test for heart rhythm analysis", "specialty": "Cardiology"},
        {"name": "Echo Cardiogram", "description": "Ultrasound imaging of the heart", "specialty": "Cardiology"},
        {"name": "TMT Test", "description": "Treadmill stress test for cardiac evaluation", "specialty": "Cardiology"},
        {"name": "MRI Brain", "description": "Magnetic resonance imaging of the brain", "specialty": "Neurology"},
        {"name": "EEG Test", "description": "Electroencephalogram for brain activity monitoring", "specialty": "Neurology"},
        {"name": "Knee Replacement Surgery", "description": "Total knee arthroplasty procedure", "specialty": "Orthopedics"},
        {"name": "Hip Replacement Surgery", "description": "Total hip arthroplasty procedure", "specialty": "Orthopedics"},
        {"name": "Endoscopy", "description": "Gastrointestinal endoscopy examination", "specialty": "Gastroenterology"},
        {"name": "Colonoscopy", "description": "Colon examination for screening and diagnosis", "specialty": "Gastroenterology"},
        {"name": "Diabetes Management", "description": "Comprehensive diabetes care and monitoring", "specialty": "Endocrinology"},
        {"name": "Thyroid Function Test", "description": "Blood tests for thyroid hormone levels", "specialty": "Endocrinology"},
        {"name": "Dialysis", "description": "Hemodialysis treatment for kidney failure", "specialty": "Nephrology"},
        {"name": "Chemotherapy", "description": "Cancer treatment with chemotherapy drugs", "specialty": "Oncology"},
        {"name": "Pediatric Vaccination", "description": "Childhood immunization services", "specialty": "Pediatrics"},
        {"name": "Prenatal Checkup", "description": "Pregnancy monitoring and care", "specialty": "Obstetrics and Gynecology"},
    ]
    
    services = []
    for data in services_data:
        service = Service(
            name=data["name"],
            description=data["description"],
            specialty_id=specialties.get(data["specialty"]),
            unit_id=rng.choice(unit_ids) if rng.choice([True, False]) else None,
            search_terms=data["name"].lower().split(),
            is_sample=True,
        )
        db.add(service)
        services.append(service)
    
    db.commit()
    for s in services:
        db.refresh(s)
    
    logger.info(f"Seeded {len(services)} services.")
    return {s.name: s.id for s in services}


def seed_packages(db: Session, units: dict, specialties: dict) -> dict:
    """Seed sample health and care packages."""
    if db.query(Package.id).first() is not None:
        logger.debug("Packages already seeded, skipping.")
        return {}
    
    rng = random.Random(SEED)
    unit_ids = list(units.values())
    
    packages_data = [
        {"name": "Executive Health Checkup", "description": "Comprehensive health screening for executives including blood tests, cardiac evaluation, and imaging", "specialty": "General Medicine"},
        {"name": "Master Health Checkup", "description": "Full body health screening package with detailed reports", "specialty": "General Medicine"},
        {"name": "Cardiac Care Package", "description": "Complete heart health evaluation including ECG, Echo, and cardiologist consultation", "specialty": "Cardiology"},
        {"name": "Diabetes Care Package", "description": "Diabetes screening and management package with diet consultation", "specialty": "Endocrinology"},
        {"name": "Women's Health Package", "description": "Comprehensive health screening for women including gynecological examination", "specialty": "Obstetrics and Gynecology"},
        {"name": "Senior Citizen Health Package", "description": "Health screening designed for elderly patients with age-related tests", "specialty": "General Medicine"},
        {"name": "Child Health Package", "description": "Pediatric health checkup with growth monitoring and vaccinations", "specialty": "Pediatrics"},
        {"name": "Cancer Screening Package", "description": "Early detection screening for common cancers with tumor markers", "specialty": "Oncology"},
    ]
    
    packages = []
    for data in packages_data:
        package = Package(
            name=data["name"],
            description=data["description"],
            specialty_id=specialties.get(data["specialty"]),
            unit_id=rng.choice(unit_ids) if rng.choice([True, False]) else None,
            search_terms=["checkup", "package", "health"] + data["name"].lower().split(),
            is_sample=True,
        )
        db.add(package)
        packages.append(package)
    
    db.commit()
    for p in packages:
        db.refresh(p)
    
    logger.info(f"Seeded {len(packages)} packages.")
    return {p.name: p.id for p in packages}


def seed_blogs(db: Session) -> dict:
    """Seed sample blog content."""
    if db.query(Blog.id).first() is not None:
        logger.debug("Blogs already seeded, skipping.")
        return {}
    
    blogs_data = [
        {"title": "Understanding Heart Disease", "summary": "Learn about the risk factors and prevention strategies for cardiovascular disease.", "topic": "Cardiology"},
        {"title": "Managing Diabetes Effectively", "summary": "Tips and strategies for living well with diabetes through diet and lifestyle changes.", "topic": "Endocrinology"},
        {"title": "Bone Health After 40", "summary": "Important information about maintaining strong bones as you age.", "topic": "Orthopedics"},
        {"title": "Mental Health Matters", "summary": "Breaking the stigma around mental health and seeking help when needed.", "topic": "Psychiatry"},
        {"title": "Childhood Vaccinations Guide", "summary": "A comprehensive guide to recommended vaccinations for children.", "topic": "Pediatrics"},
        {"title": "Pregnancy Nutrition Tips", "summary": "Essential nutrition advice for a healthy pregnancy.", "topic": "Obstetrics and Gynecology"},
        {"title": "Skin Care Basics", "summary": "Daily skin care routines for healthy, glowing skin.", "topic": "Dermatology"},
        {"title": "Preventing Stroke", "summary": "Recognizing stroke symptoms and reducing your risk.", "topic": "Neurology"},
    ]
    
    blogs = []
    for data in blogs_data:
        blog = Blog(
            title=data["title"],
            summary=data["summary"],
            topic=data["topic"],
            is_sample=True,
        )
        db.add(blog)
        blogs.append(blog)
    
    db.commit()
    for b in blogs:
        db.refresh(b)
    
    logger.info(f"Seeded {len(blogs)} blogs.")
    return {b.title: b.id for b in blogs}


def seed_videos(db: Session) -> dict:
    """Seed sample video content."""
    if db.query(Video.id).first() is not None:
        logger.debug("Videos already seeded, skipping.")
        return {}
    
    videos_data = [
        {"title": "Heart Healthy Diet", "summary": "Nutritionist explains the best foods for cardiovascular health.", "topic": "Cardiology"},
        {"title": "Exercise for Diabetes", "summary": "Safe and effective exercises for managing blood sugar levels.", "topic": "Endocrinology"},
        {"title": "Knee Pain Relief Exercises", "summary": "Physical therapist demonstrates exercises to reduce knee pain.", "topic": "Orthopedics"},
        {"title": "Meditation for Beginners", "summary": "A guided meditation session for stress relief and mental wellness.", "topic": "Psychiatry"},
        {"title": "Baby Care Essentials", "summary": "New parents guide to caring for their newborn.", "topic": "Pediatrics"},
        {"title": "Prenatal Yoga", "summary": "Safe yoga poses for pregnant women.", "topic": "Obstetrics and Gynecology"},
    ]
    
    videos = []
    for data in videos_data:
        video = Video(
            title=data["title"],
            summary=data["summary"],
            topic=data["topic"],
            is_sample=True,
        )
        db.add(video)
        videos.append(video)
    
    db.commit()
    for v in videos:
        db.refresh(v)
    
    logger.info(f"Seeded {len(videos)} videos.")
    return {v.title: v.id for v in videos}


def seed_health_tips(db: Session) -> dict:
    """Seed sample health tips."""
    if db.query(HealthTip.id).first() is not None:
        logger.debug("Health tips already seeded, skipping.")
        return {}
    
    tips_data = [
        {"title": "Stay Hydrated", "body": "Drink at least 8 glasses of water daily to maintain proper hydration and support bodily functions.", "topic": "General Health"},
        {"title": "Get Enough Sleep", "body": "Aim for 7-9 hours of quality sleep each night to allow your body to rest and recover.", "topic": "General Health"},
        {"title": "Exercise Regularly", "body": "Engage in at least 30 minutes of moderate physical activity most days of the week.", "topic": "Fitness"},
        {"title": "Eat More Vegetables", "body": "Include a variety of colorful vegetables in your diet for essential vitamins and minerals.", "topic": "Nutrition"},
        {"title": "Manage Stress", "body": "Practice relaxation techniques like deep breathing, meditation, or yoga to reduce stress.", "topic": "Mental Health"},
        {"title": "Regular Health Checkups", "body": "Schedule annual health screenings to catch potential issues early.", "topic": "Preventive Care"},
    ]
    
    tips = []
    for data in tips_data:
        tip = HealthTip(
            title=data["title"],
            body=data["body"],
            topic=data["topic"],
            is_sample=True,
        )
        db.add(tip)
        tips.append(tip)
    
    db.commit()
    for t in tips:
        db.refresh(t)
    
    logger.info(f"Seeded {len(tips)} health tips.")
    return {t.title: t.id for t in tips}


def seed_audience_cohorts(db: Session) -> dict:
    """Seed sample audience cohorts for notification targeting."""
    if db.query(AudienceCohort.id).first() is not None:
        logger.debug("Audience cohorts already seeded, skipping.")
        return {}
    
    cohorts_data = [
        {"name": "Lapsed Users", "rule_type": "lapsed_user"},
        {"name": "Health Checkup Due", "rule_type": "health_checkup_due"},
        {"name": "Chronic Condition Patients", "rule_type": "chronic_condition"},
        {"name": "Preventive Care Seekers", "rule_type": "preventive_care"},
    ]
    
    cohorts = []
    for data in cohorts_data:
        cohort = AudienceCohort(
            name=data["name"],
            rule_type=data["rule_type"],
            is_sample=True,
        )
        db.add(cohort)
        cohorts.append(cohort)
    
    db.commit()
    for c in cohorts:
        db.refresh(c)
    
    logger.info(f"Seeded {len(cohorts)} audience cohorts.")
    return {c.name: c.id for c in cohorts}


def seed_sample_users(db: Session, units: dict) -> dict:
    """Seed sample user accounts with related data."""
    if db.query(User.id).first() is not None:
        logger.debug("Users already seeded, skipping.")
        return {}
    
    from app.services.auth import hash_password
    
    rng = random.Random(SEED)
    unit_ids = list(units.values())
    
    users_data = [
        {"email": "john.doe@example.com", "role": "user"},
        {"email": "jane.smith@example.com", "role": "user"},
        {"email": "admin@fortis.example.com", "role": "admin"},
    ]
    
    users = []
    for i, data in enumerate(users_data):
        user = User(
            email=data["email"],
            password_hash=hash_password("SamplePassword123!"),
            role=data["role"],
            unique_customer_id=generate_unique_customer_id(),
            is_sample=True,
            last_active_at=datetime.utcnow() - timedelta(days=rng.randint(0, 60)),
        )
        db.add(user)
        users.append(user)
    
    db.commit()
    for u in users:
        db.refresh(u)
    
    logger.info(f"Seeded {len(users)} sample users.")
    return {u.email: u.id for u in users}


def seed_mock_data(db: Session) -> None:
    """Seed all mock data in the correct dependency order."""
    logger.info("Starting mock data seeding...")
    
    try:
        # Seed in dependency order
        clusters = seed_clusters(db)
        locations = seed_locations(db)
        units = seed_units(db, clusters, locations)
        specialties = seed_specialties(db)
        doctors = seed_doctors(db, units, specialties)
        services = seed_services(db, units, specialties)
        packages = seed_packages(db, units, specialties)
        blogs = seed_blogs(db)
        videos = seed_videos(db)
        health_tips = seed_health_tips(db)
        audience_cohorts = seed_audience_cohorts(db)
        users = seed_sample_users(db, units)
        
        logger.info("Mock data seeding completed successfully.")
        
    except Exception as e:
        logger.exception(f"Mock data seeding failed: {e}")
        db.rollback()
        raise


def seed_data_on_startup() -> None:
    """Seed data on application startup if tables are empty."""
    from app.database import SessionLocal
    
    db = SessionLocal()
    try:
        # Create tables if they don't exist
        Base.metadata.create_all(bind=engine)
        
        # Seed mock data
        seed_mock_data(db)
        
    except Exception as e:
        logger.exception(f"Startup seeding failed: {e}")
    finally:
        db.close()
