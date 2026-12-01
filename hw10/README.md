# hw10 - kubernetes

Image built from `cohorts/2026/homework/05-deployment` as `zoomcamp-model:2026-hw10`,
loaded into a kind cluster named `mlzoomcamp-2026`, deployed with the manifests in this folder.

Tools: kind 0.30.0, kubectl v1.36.1, Docker 29.7.2.

```
docker run --rm -p 9696:9696 zoomcamp-model:2026-hw10
python q6_test.py
{'conversion_probability': 0.769799, 'conversion': True}

kubectl get services --context kind-mlzoomcamp-2026
kubernetes   ClusterIP   10.96.0.1   <none>   443/TCP

kubectl port-forward service/subscription 9696:80 --context kind-mlzoomcamp-2026
python q6_test.py
{'conversion_probability': 0.769799, 'conversion': True}

kubectl get hpa subscription-hpa --context kind-mlzoomcamp-2026
subscription-hpa   Deployment/subscription   cpu: <unknown>/20%   1   3
```

Same probability from the plain container and through the service. HPA target shows
`<unknown>` because kind has no metrics-server by default. Cluster deleted afterwards.
