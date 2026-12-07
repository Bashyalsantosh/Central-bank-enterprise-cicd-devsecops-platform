# Central-bank-enterprise-cicd-devsecops-platform
nrb-enterprise-cicd-devsecops-platform/
│
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   ├── security.yml
│   │   └── release.yml
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── dependabot.yml
│
├── application/
│   ├── backend/
│   │   ├── app/
│   │   │   ├── api/
│   │   │   ├── core/
│   │   │   ├── models/
│   │   │   ├── schemas/
│   │   │   ├── services/
│   │   │   ├── database.py
│   │   │   └── main.py
│   │   ├── tests/
│   │   ├── Dockerfile
│   │   ├── requirements.txt
│   │   └── pytest.ini
│   │
│   ├── transaction-service/
│   ├── reporting-service/
│   └── payment-monitoring/
│
├── database/
│   ├── migrations/
│   ├── init/
│   └── backup/
│
├── docker/
│   ├── docker-compose.yml
│   └── postgres/
│
├── jenkins/
│   ├── Jenkinsfile
│   └── plugins.txt
│
├── security/
│   ├── gitleaks/
│   ├── trivy/
│   ├── checkov/
│   ├── sonarqube/
│   ├── zap/
│   └── sbom/
│
├── infrastructure/
│   ├── terraform/
│   │   ├── modules/
│   │   │   ├── vpc/
│   │   │   ├── iam/
│   │   │   ├── security-groups/
│   │   │   └── compute/
│   │   ├── environments/
│   │   │   ├── dev/
│   │   │   └── staging/
│   │   └── backend.tf
│   │
│   └── ansible/
│       ├── inventory/
│       ├── playbooks/
│       └── roles/
│
├── kubernetes/
│   ├── base/
│   ├── overlays/
│   ├── namespaces/
│   ├── rbac/
│   └── network-policies/
│
├── helm/
│   └── banking-platform/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
│
├── gitops/
│   └── argocd/
│       ├── applications/
│       └── projects/
│
├── monitoring/
│   ├── prometheus/
│   ├── grafana/
│   ├── loki/
│   └── alertmanager/
│
├── disaster-recovery/
│   ├── scripts/
│   ├── backup/
│   ├── restore/
│   └── runbooks/
│
├── docs/
│   ├── architecture/
│   ├── deployment/
│   ├── security/
│   ├── operations/
│   └── incident-management/
│
├── scripts/
├── reports/
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
