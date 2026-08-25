# Engineering High-Performance AI Workloads at Scale

## Thesis

High-performance AI is an interaction between compute, memory, storage,
networking and orchestration.

```text
System Performance =
compute
+ memory
+ storage
+ networking
+ scheduling
+ batching
+ serialization
+ orchestration
```

## Inference

Tune:

- batching
- concurrency
- model size
- quantization
- memory placement
- request routing
- cache behavior
- accelerator utilization

## Training

Consider:

- data parallelism
- model parallelism
- checkpoint strategy
- distributed storage
- data-loader performance
- network bandwidth
- fault recovery

## Operational reality

GPU utilization alone is not a sufficient performance metric. A GPU can be
busy while the end-to-end application remains slow because requests spend most
of their time waiting on data, networking or queues.

Measure the whole path.
