// Declarative Jenkins Pipeline — Playwright AI QA Framework
// Owner: QA-007 — Lucas Silva (DevOps & CI/CD Engineer)
// Secrets MUST be stored in Jenkins Credentials Store (never hardcoded).

pipeline {
    agent {
        docker {
            image 'mcr.microsoft.com/playwright/python:v1.49.1-noble'
            args '-u root'
        }
    }

    parameters {
        choice(name: 'TEST_ENV', choices: ['staging', 'dev', 'prod'], description: 'Target environment')
        choice(name: 'MARKER', choices: ['smoke', 'regression', 'ai', 'auth', 'checkout'], description: 'Pytest marker')
        choice(name: 'BROWSER', choices: ['chromium', 'firefox', 'webkit'], description: 'Browser engine')
    }

    environment {
        HEADLESS = 'true'
        // Bind secrets securely from Jenkins Credentials Store
        SAUCE_USERNAME = credentials('sauce-username')
        SAUCE_PASSWORD = credentials('sauce-password')
        AI_API_KEY     = credentials('ai-api-key')
    }

    stages {
        stage('Checkout & Install') {
            steps {
                sh 'python3 -m pip install --upgrade pip'
                sh 'python3 -m pip install -e ".[dev]"'
            }
        }

        stage('Static Analysis') {
            steps {
                sh 'ruff check src tests agents'
                sh 'mypy'
            }
        }

        stage('Run Playwright & AI Tests') {
            steps {
                sh "pytest -m ${params.MARKER} --browser ${params.BROWSER} --alluredir=allure-results"
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**, screenshots/**, allure-results/**', allowEmptyArchive: true
            publishHTML(target: [
                allowMissing: true,
                alwaysLinkToLastBuild: true,
                keepAll: true,
                reportDir: 'reports',
                reportFiles: 'report.html',
                reportName: 'Playwright HTML Report'
            ])
        }
        cleanup {
            cleanWs()
        }
    }
}
