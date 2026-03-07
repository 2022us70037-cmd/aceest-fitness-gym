// ACEest Fitness & Gym - Jenkins BUILD pipeline
// Configure Jenkins: New Item -> Pipeline -> Pipeline script from SCM -> Git -> repo URL
// Trigger: GitHub hook or Poll SCM (e.g. H/5 * * * * for every 5 min)
pipeline {
    agent any

    environment {
        PYTHON = 'python3'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build & Lint') {
            steps {
                sh '''
                    python3 -m venv venv || true
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    flake8 app/ app.py --count --select=E9,F63,F7,F82 --show-source --statistics || true
                    flake8 app/ app.py --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest tests/ -v --tb=short
                '''
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t aceest-fitness-gym:${BUILD_NUMBER} .'
            }
        }
    }

}
