from kubernetes import client, config

def check_pod_health():
    # 1. Load your local Minikube/Kubeconfig credentials
    try:
        config.load_kube_config()
    except Exception as e:
        print(f"Error loading kubeconfig: {e}")
        return

    # 2. Create an API instance to talk to 'Core' resources (Pods, Nodes, etc.)
    v1 = client.CoreV1Api()

    print(f"{'NAMESPACE':<15} {'POD NAME':<40} {'STATUS':<15} {'RESTARTS':<10}")
    print("-" * 85)

    # 3. List pods in all namespaces
    pods = v1.list_pod_for_all_namespaces(watch=False)

    for pod in pods.items:
        name = pod.metadata.name
        namespace = pod.metadata.namespace
        status = pod.status.phase
        
        # Get restart count from the first container in the pod
        restarts = 0
        if pod.status.container_statuses:
            restarts = pod.status.container_statuses[0].restart_count

        # 4. Logic: Flag unhealthy pods
        # We consider a pod "Unhealthy" if it's not Running OR has more than 5 restarts
        health_icon = "✅"
        if status != "Running" or restarts > 5:
            health_icon = "❌ ALERT"

        print(f"{namespace:<15} {name:<40} {status:<15} {restarts:<10} {health_icon}")

if __name__ == "__main__":
    check_pod_health()
