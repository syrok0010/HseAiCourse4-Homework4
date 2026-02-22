COLUMN_RAW_SALARY = 'ЗП'
COLUMN_GENDER_AGE = 'Пол, возраст'
COLUMN_EXPERIENCE = 'Опыт (двойное нажатие для полной версии)'
COLUMN_POSITION = 'Ищет работу на должность:'
COLUMN_CITY = 'Город'
COLUMN_EMPLOYMENT = 'Занятость'
COLUMN_SCHEDULE = 'График'
COLUMN_EDUCATION = 'Образование и ВУЗ'
COLUMN_LAST_JOB = 'Последенее/нынешнее место работы'
COLUMN_LAST_POSITION = 'Последеняя/нынешняя должность'
COLUMN_RESUME_UPDATE = 'Обновление резюме'
COLUMN_AUTO = 'Авто'

COLUMN_SALARY_RUB = 'Salary_RUB'
COLUMN_GENDER = 'Gender'
COLUMN_AGE = 'Age'
COLUMN_EXPERIENCE_MONTHS = 'Experience_Months'
COLUMN_EDUCATION_LEVEL = 'Education_Level'
COLUMN_SENIORITY_LEVEL = 'Seniority_Level'
COLUMN_JOB_CATEGORY = 'Job_Category'
COLUMN_RELOCATION = 'Relocation'
COLUMN_BUSINESS_TRIP = 'BusinessTrip'
COLUMN_IS_MILLION_CITY = 'Is_Million_City'
COLUMN_IS_MOSCOW = 'Is_Moscow'
COLUMN_IS_SPB = 'Is_SPb'
COLUMN_IS_FOREIGN_CITY = 'Is_Foreign_City'
COLUMN_MAIN_SCHEDULE = 'Main_Schedule'
COLUMN_MAIN_EMPLOYMENT = 'Main_Employment'
COLUMN_AGE_EXPERIENCE_RATIO = 'Age_Experience_Ratio'
COLUMN_EXPERIENCE_SQUARED = 'Experience_Squared'
COLUMN_AGE_SQUARED = 'Age_Squared'
COLUMN_EXPERIENCE_YEARS = 'Experience_Years'
COLUMN_SENIOR_IN_MOSCOW = 'Senior_In_Moscow'
COLUMN_SENIOR_IN_SPB = 'Senior_In_SPb'
COLUMN_EDUCATION_SENIORITY = 'Education_Seniority'

SALARY_MIN = 5000
SALARY_MAX = 1_000_000

EXPERIENCE_MAX_MONTHS = 600
EXPERIENCE_MIN_WORK_AGE = 10

EDUCATION_MAP = {
    'higher': 3,
    'высшее': 3,
    'incomplete': 2,
    'неоконченное высшее': 2,
    'special': 1,
    'среднее специальное': 1,
    'secondary': 0,
    'среднее': 0,
}

SENIORITY_KEYWORDS = {
    'junior': ['junior', 'младший', 'стажёр', 'стажер', 'помощник', 'ассистент'],
    'middle': ['middle', 'миддл'],
    'senior': ['senior', 'старший', 'ведущий', 'синьор', 'сеньор'],
    'lead': ['lead', 'главный', 'руководитель', 'директор', 'начальник',
             'заведующий', 'head', 'team lead', 'тимлид', 'архитектор']
}

JOB_CATEGORIES = {
    'developer': ['программист', 'разработчик', 'developer', 'backend', 'frontend',
                  'fullstack', 'python', 'java', 'javascript', 'c++', 'c#', 'golang',
                  '1с', '1c', 'php', 'ruby', 'swift', 'kotlin', 'mobile', 'ios', 'android',
                  'веб-разработчик', 'software engineer'],
    'devops': ['devops', 'sre', 'деплой', 'kubernetes', 'docker', 'ci/cd'],
    'analyst': ['аналитик', 'analyst', 'bi ', 'бизнес-аналитик', 'системный аналитик',
                'data analyst', 'продуктовый аналитик'],
    'data_science': ['data scientist', 'data science', 'ml ', 'machine learning',
                     'ml-инженер', 'нейросет'],
    'sysadmin': ['системный администратор', 'сисадмин', 'администратор', 'admin',
                 'network', 'сетевой', 'linux', 'windows admin'],
    'manager': ['менеджер', 'manager', 'управляющий', 'координатор'],
    'project_manager': ['менеджер проект', 'project manager', 'pm ', 'руководитель проект',
                       'scrum', 'agile', 'product owner', 'продакт'],
    'engineer': ['инженер', 'engineer', 'технолог', 'конструктор'],
    'qa': ['тестировщик', 'qa', 'test', 'quality assurance', 'автотест'],
    'support': ['поддержк', 'support', 'техподдержк', 'helpdesk', 'service desk'],
    'designer': ['дизайнер', 'designer', 'ui', 'ux', 'графический', 'художник'],
    'marketing': ['маркетолог', 'marketing', 'smm', 'seo', 'контент', 'pr '],
    'sales': ['продавец', 'sales', 'продаж', 'торговый представитель'],
    'hr': ['hr', 'рекрутер', 'кадр', 'recruiter', 'talent'],
    'security': ['безопасност', 'security', 'информационная безопасность', 'pentest']
}

MILLION_CITIES = [
    'москва', 'санкт-петербург', 'новосибирск', 'екатеринбург',
    'казань', 'нижний новгород', 'челябинск', 'самара', 'омск',
    'ростов-на-дону', 'уфа', 'красноярск', 'воронеж', 'пермь', 'волгоград'
]

MOSCOW_KEYWORDS = ['москва', 'moscow', 'мск']
SPB_KEYWORDS = ['санкт-петербург', 'петербург', 'спб', 'saint petersburg', 'st. petersburg']
FOREIGN_CITIES = ['алматы', 'минск', 'киев', 'ташкент', 'баку', 'астана', 'бишкек', 'тбилиси']

RELOCATION_READY = 'готов к переезду'
RELOCATION_NOT_READY = 'не готов к переезду'
BUSINESS_TRIP_READY = 'готов к командировкам'
BUSINESS_TRIP_NOT_READY = 'не готов к командировкам'

GENDER_MALE = ['мужчина', 'male']
GENDER_FEMALE = ['женщина', 'female']

EXPERIENCE_NOT_SPECIFIED = 'Не указано'
