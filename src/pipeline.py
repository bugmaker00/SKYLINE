def run_pipeline(stages):
    results = []
    for stage in stages:
        # TODO
        results.append(stage())
    return results
