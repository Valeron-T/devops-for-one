## Devops For One: Observability on a Single EC2

_A beginner-friendly series on logging and monitoring FastAPI, Scrapy, Celery, and Docker containers using Prometheus, Grafana, and the EFK stack—all on one self-hosted machine._

This setup gives you centralized logging, metrics, and dashboards with minimal moving parts — ideal for small projects, self-hosted environments, small prod or dev/test workloads.

Visit my medium publication for more detailed explaination: 
1. [Observability on a Single EC2 - Intro & Setup ](https://medium.com/@valerontoscano/devops-for-one-observability-on-a-single-ec2-8486954ba854)
2. [Shipping Logs to Elasticsearch with Fluent Bit](https://medium.com/@valerontoscano/devops-for-one-shipping-logs-to-elasticsearch-with-fluent-bit-4d7cabc452ef)
3. [Auto-SSL/TLS with Traefik and Let’s Encrypt](https://medium.com/@valerontoscano/devops-for-one-shipping-logs-to-elasticsearch-with-fluent-bit-4d7cabc452ef)

***
### Pre-requisites

1. VM with atleast 2 CPUs and 4GB RAM
2. Docker Compose Installed
3. Domain (optional)
***


### Getting Started
#### 1. **Clone the repo**

```bash
git clone https://github.com/Valeron-T/devops-for-one.git
cd devops-for-one
```

* * *
#### 2. **Start the stack**

```bash
docker compose --profile traefik up -d
docker compose --profile services up -d
```

This will spin up:
* Elasticsearch
* Kibana
* Prometheus
* Grafana
* Traefik (for routing via subdomains like `kibana.localhost`, `grafana.localhost`)

Generally you will have services running from different docker compose files. Traefik makes use of labels specified from these files to automatically detect what configuration should be applied to the container using docker sockets.

> 🔧 Add entries to your `/etc/hosts` if you're running locally:

```
127.0.0.1 kibana.localhost grafana.localhost prometheus.localhost
```

* * *
#### 3. Setup Grafana

- To ensure grafana and prometheus is setup correctly, visit `grafana.localhost`
- You should see the login page. Login with the admin user whose initial password is admin. (This is configured in the compose file).  Set a new safe password as prompted after login.
- Add Prometheus as a data source.
- Ensure grafana can read data from prometheus.

#### 4. Setting Up Elasticsearch & Kibana Access
- The official elasticsearch docs https://www.elastic.co/docs/deploy-manage/security/set-up-minimal-security have explained the user setup process clearly. We will refer the same.
- By default, Elasticsearch enables security features like authentication and role-based access control — which is great, but you’ll need to **manually reset passwords** the first time you start the stack.

##### Step 1: Exec into the Elasticsearch container

```bash
docker exec -it elasticsearch bash
```

Inside the container, you’ll use a built-in tool to reset user passwords.

* * *

##### Step 2: Reset the `elastic` superuser password

```bash
./bin/elasticsearch-reset-password -i -u elastic
```

You’ll be prompted to enter and confirm a new password.

* * *

##### Step 3: Reset the `kibana_system` user password

This user is required for Kibana to authenticate with Elasticsearch.

```bash
./bin/elasticsearch-reset-password -i -u kibana_system
```

Once both are set, you can `exit` the container.

* * *

##### Step 4: Exec into the Kibana container

```bash
docker exec -it kibana bash
```

Inside the container, we'll create the keystore and set the password for `kibana_system` user

```bash
./bin/kibana-keystore create
./bin/kibana-keystore add elasticsearch.password
```

***
##### Step 4: Restart Kibana and visit `kibana.localhost`

```bash
docker restart kibana
```

-  You should now see the kibana login page where you can login as the `elastic` user using it's credentials.

---

### Setting Up Fluent Bit

My second article describes how to create roles and users in Elasticsearch, and how to configure Fluent Bit to ship logs to Elasticsearch. Please check that out for details: [Shipping Logs to Elasticsearch with Fluent Bit](https://medium.com/@valerontoscano/devops-for-one-shipping-logs-to-elasticsearch-with-fluent-bit-4d7cabc452ef)

### Deploying the stack on an EC2 instance

My third article describes how to deploy the stack on an EC2 instance, including setting up Traefik for automatic SSL/TLS with Let's Encrypt. Please check that out for details: [Auto-SSL/TLS with Traefik and Let’s Encrypt](https://medium.com/@valerontoscano/devops-for-one-shipping-logs-to-elasticsearch-with-fluent-bit-4d7cabc452ef)