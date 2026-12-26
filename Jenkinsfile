pipeline {
  agent any
  options { disableConcurrentBuilds() }
  triggers { pollSCM('H/2 * * * *') }
  environment {
    GIT_AUTHOR_NAME = 'jenkins'
    GIT_AUTHOR_EMAIL = 'jenkins@localhost'
    GIT_COMMITTER_NAME = 'jenkins'
    GIT_COMMITTER_EMAIL = 'jenkins@localhost'
  }
  stages {
    stage('Merge dev into staging') {
      steps {
        withCredentials([gitUsernamePassword(credentialsId: 'github-token')]) {
          sh '''
            git fetch origin
            git checkout -B staging origin/staging
            git merge --no-ff --no-edit "$GIT_COMMIT"
            git push origin staging
          '''
        }
      }
    }
    stage('Test staging') {
      steps {
        sh 'uv sync --locked'
        sh 'uv run playwright install chromium'
        sh 'uv run pytest --junitxml=results/junit.xml --tracing=retain-on-failure'
      }
    }
    stage('Promote to main') {
      steps {
        withCredentials([gitUsernamePassword(credentialsId: 'github-token')]) {
          sh 'git push origin HEAD:main'
        }
      }
    }
  }
  post {
    always {
      junit allowEmptyResults: true, testResults: 'results/junit.xml'
      archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
    }
  }
}