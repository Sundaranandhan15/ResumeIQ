import re
import logging
from typing import List, Tuple, Set

logger = logging.getLogger(__name__)

# Predefined dictionary of 150+ Tech Skills with common aliases (lower case)
# Categorized for developer clarity: Languages, Frontend, Backend, DB, Cloud/DevOps, AI/ML, Tools/Protocols
SKILLS_DB = {
    # 1. Languages
    "Python": ["python", "py"],
    "Java": ["java"],
    "C++": ["c++", "cpp"],
    "C#": ["c#", "csharp", ".net"],
    "C": ["c"],
    "Go": ["go", "golang"],
    "Rust": ["rust", "rustlang"],
    "TypeScript": ["typescript", "ts"],
    "JavaScript": ["javascript", "js", "ecmascript"],
    "Ruby": ["ruby"],
    "PHP": ["php"],
    "Swift": ["swift"],
    "Kotlin": ["kotlin"],
    "Scala": ["scala"],
    "R": ["r-lang", "r programming"],
    "MATLAB": ["matlab"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "SQL": ["sql"],
    "NoSQL": ["nosql"],
    "Shell Scripting": ["shell scripting", "shell script", "shell"],
    "Bash": ["bash"],
    "PowerShell": ["powershell"],
    "Perl": ["perl"],
    "Haskell": ["haskell"],

    # 2. Frontend Technologies & Frameworks
    "React": ["react", "react.js", "reactjs"],
    "Angular": ["angular", "angular.js", "angularjs"],
    "Vue.js": ["vue", "vue.js", "vuejs"],
    "Svelte": ["svelte"],
    "Next.js": ["next.js", "nextjs"],
    "Nuxt.js": ["nuxt.js", "nuxtjs"],
    "Redux": ["redux", "redux-toolkit"],
    "Zustand": ["zustand"],
    "Recoil": ["recoil"],
    "Tailwind CSS": ["tailwindcss", "tailwind"],
    "Bootstrap": ["bootstrap"],
    "jQuery": ["jquery"],
    "Webpack": ["webpack"],
    "Vite": ["vite"],
    "Sass": ["sass", "scss"],
    "Less": ["less"],
    "Material UI": ["material ui", "mui"],
    "Semantic UI": ["semantic ui"],
    "Gatsby": ["gatsby"],
    "Astro": ["astro"],
    "SolidJS": ["solidjs", "solid.js"],
    "Remix": ["remix"],
    "Preact": ["preact"],
    "Alpine.js": ["alpine.js", "alpinejs"],
    "Ember.js": ["ember.js", "emberjs"],

    # 3. Backend Technologies & Frameworks
    "FastAPI": ["fastapi"],
    "Django": ["django", "drf"],
    "Flask": ["flask"],
    "Express.js": ["express", "express.js", "expressjs"],
    "NestJS": ["nestjs", "nest.js"],
    "Spring Boot": ["spring boot", "springboot", "spring"],
    "ASP.NET Core": ["asp.net core", "aspnetcore", "asp.net"],
    "Laravel": ["laravel"],
    "Ruby on Rails": ["ruby on rails", "rails", "ror"],
    "Gin": ["gin"],
    "Fiber": ["fiber"],
    "Koa": ["koa"],
    "Symfony": ["symfony"],
    "Phoenix": ["phoenix"],
    "Django REST Framework": ["django rest framework", "drf"],
    "Tornado": ["tornado"],
    "Sanic": ["sanic"],
    "Micronaut": ["micronaut"],
    "Quarkus": ["quarkus"],
    "Play Framework": ["play framework"],
    "Fastify": ["fastify"],
    "GraphQL": ["graphql"],
    "gRPC": ["grpc"],
    "WebSockets": ["websockets", "websocket"],

    # 4. Databases & Data Storage
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "SQLite": ["sqlite"],
    "MongoDB": ["mongodb", "mongo"],
    "Redis": ["redis"],
    "Cassandra": ["cassandra"],
    "Elasticsearch": ["elasticsearch", "elastic"],
    "DynamoDB": ["dynamodb"],
    "Firebase Realtime Database": ["firebase realtime database"],
    "Neo4j": ["neo4j"],
    "MariaDB": ["mariadb"],
    "Oracle Database": ["oracle", "oracle database"],
    "Microsoft SQL Server": ["mssql", "sql server"],
    "CouchDB": ["couchdb"],
    "InfluxDB": ["influxdb"],
    "Firebase Firestore": ["firestore", "firebase firestore"],
    "Supabase": ["supabase"],
    "ClickHouse": ["clickhouse"],
    "CockroachDB": ["cockroachdb"],
    "Memcached": ["memcached"],

    # 5. Cloud & DevOps & System Admin
    "AWS": ["aws", "amazon web services", "ec2", "s3", "lambda"],
    "Azure": ["azure", "microsoft azure"],
    "GCP": ["gcp", "google cloud platform", "google cloud"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes", "k8s"],
    "Jenkins": ["jenkins"],
    "GitHub Actions": ["github actions"],
    "GitLab CI": ["gitlab ci", "gitlab ci/cd"],
    "Terraform": ["terraform"],
    "Ansible": ["ansible"],
    "Chef": ["chef"],
    "Puppet": ["puppet"],
    "CircleCI": ["circleci"],
    "Nginx": ["nginx"],
    "Apache": ["apache"],
    "Heroku": ["heroku"],
    "Netlify": ["netlify"],
    "Vercel": ["vercel"],
    "Prometheus": ["prometheus"],
    "Grafana": ["grafana"],
    "ELK Stack": ["elk stack", "elk"],
    "Datadog": ["datadog"],
    "Travis CI": ["travis ci"],
    "Cloudflare": ["cloudflare"],
    "OpenStack": ["openstack"],

    # 6. Machine Learning & AI & Data Science
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],
    "NLP": ["nlp", "natural language processing"],
    "Computer Vision": ["computer vision", "cv"],
    "PyTorch": ["pytorch"],
    "TensorFlow": ["tensorflow", "tf"],
    "Keras": ["keras"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "SciPy": ["scipy"],
    "Matplotlib": ["matplotlib"],
    "Seaborn": ["seaborn"],
    "Hugging Face": ["hugging face", "huggingface"],
    "OpenCV": ["opencv"],
    "LangChain": ["langchain"],
    "LLM": ["llm", "large language model", "large language models"],
    "Generative AI": ["generative ai", "genai"],
    "RAG": ["rag", "retrieval augmented generation"],

    # 7. Tools & Architectures & Methodologies
    "Git": ["git", "github", "gitlab", "bitbucket"],
    "REST API": ["rest api", "restful api", "restful apis", "restful"],
    "Microservices": ["microservices", "microservice"],
    "Serverless": ["serverless"],
    "Docker Compose": ["docker compose", "docker-compose"],
    "OAuth": ["oauth", "oauth2"],
    "JWT": ["jwt", "json web token"],
    "CI/CD": ["ci/cd", "cicd", "continuous integration"],
    "Agile": ["agile"],
    "Scrum": ["scrum"],
    "Jira": ["jira"],
    "Postman": ["postman"],
    "Swagger": ["swagger", "openapi"],
    "Celery": ["celery"],
    "RabbitMQ": ["rabbitmq"],
    "Apache Kafka": ["kafka", "apache kafka"],
    "React Native": ["react native", "reactnative"],
    "Flutter": ["flutter"],
    "Xamarin": ["xamarin"],
    "Apache Spark": ["spark", "apache spark"],
    "Hadoop": ["hadoop"]
}

def levenshtein_distance(s1: str, s2: str) -> int:
    """Calculates Levenshtein distance between two strings s1 and s2."""
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    
    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
        
    return previous_row[-1]

def extract_skills_from_text(text: str) -> Set[str]:
    text_lower = text.lower()
    matched = set()
    for skill_name, aliases in SKILLS_DB.items():
        for alias in aliases:
            alias_lower = alias.lower()
            # For skills with special chars (C++, C#, .NET), use plain substring matching
            if any(char in alias_lower for char in ['+', '#', '.']):
                if alias_lower in text_lower:
                    matched.add(skill_name)
                    break
            else:
                # Standard case-insensitive word boundary match
                pattern = r'\b' + re.escape(alias_lower) + r'\b'
                if re.search(pattern, text_lower):
                    matched.add(skill_name)
                    break
    return matched

def extract_skills(resume_text: str, job_text: str) -> Tuple[List[str], List[str]]:
    """
    Extracts lists of skills from both the resume text and the job description text.
    Simple case-insensitive match for normal words and substring match for special chars.
    """
    resume_skills = sorted(list(extract_skills_from_text(resume_text)))
    job_skills = sorted(list(extract_skills_from_text(job_text)))
    
    logger.info(f"Resume skills found: {resume_skills}")
    logger.info(f"Job skills found: {job_skills}")
    
    return resume_skills, job_skills
