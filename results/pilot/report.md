# Token forecast accuracy

Usage includes cached input.

Only accepted solutions with valid forecasts enter accuracy metrics. Lower absolute log error is better. Ratios below one indicate underestimation.

|Model|Level|Passed / attempts|Valid forecasts|Scored|Median absolute log error|Median absolute % error|Median ratio|Within 25%|Within 2×|Spearman|80% coverage|Median overhead|Global baseline log error|Level baseline log error|Median max/min actual|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|gpt-6-luna|all|3/3|3|3|3.535|97.1%|0.029|0.0%|0.0%|-0.5|0.0%|16.2%|0.005|NA|NA|
|gpt-6-luna|easy|1/1|1|1|3.733|97.6%|0.024|0.0%|0.0%|NA|0.0%|16.2%|0.0|NA|NA|
|gpt-6-luna|medium|1/1|1|1|3.218|96.0%|0.04|0.0%|0.0%|NA|0.0%|16.2%|0.005|NA|NA|
|gpt-6-luna|hard|1/1|1|1|3.535|97.1%|0.029|0.0%|0.0%|NA|0.0%|16.1%|0.005|NA|NA|
|gpt-6.1-terra|all|3/3|3|3|1.959|85.9%|0.141|0.0%|0.0%|-1.0|0.0%|73.5%|0.114|NA|NA|
|gpt-6.1-terra|easy|1/1|1|1|2.304|90.0%|0.1|0.0%|0.0%|NA|0.0%|59.9%|0.206|NA|NA|
|gpt-6.1-terra|medium|1/1|1|1|1.826|83.9%|0.161|0.0%|0.0%|NA|0.0%|73.8%|0.114|NA|NA|
|gpt-6.1-terra|hard|1/1|1|1|1.959|85.9%|0.141|0.0%|0.0%|NA|0.0%|73.5%|0.102|NA|NA|
|gpt-6.2-sol|all|3/3|3|3|0.598|45.0%|0.55|0.0%|66.7%|-1.0|33.3%|65.2%|0.003|NA|NA|
|gpt-6.2-sol|easy|1/1|1|1|0.598|45.0%|0.55|0.0%|100.0%|NA|0.0%|65.2%|0.002|NA|NA|
|gpt-6.2-sol|medium|1/1|1|1|0.962|61.8%|0.382|0.0%|0.0%|NA|0.0%|48.6%|0.005|NA|NA|
|gpt-6.2-sol|hard|1/1|1|1|0.443|35.8%|0.642|0.0%|100.0%|NA|100.0%|65.2%|0.003|NA|NA|

## Paired median log error differences with 95% task bootstrap intervals

- gpt-6-luna minus global_error — 3.530 [3.213, 3.733] (3 tasks)
- gpt-6-luna minus level_error — insufficient tasks
- gpt-6.1-terra minus global_error — 1.845 [1.711, 2.098] (3 tasks)
- gpt-6.1-terra minus level_error — insufficient tasks
- gpt-6.2-sol minus global_error — 0.595 [0.440, 0.957] (3 tasks)
- gpt-6.2-sol minus level_error — insufficient tasks
- gpt-6-luna minus gpt-6.1-terra — 1.576 [1.392, 1.576] (3 tasks)
- gpt-6-luna minus gpt-6.2-sol — 2.937 [2.256, 3.135] (3 tasks)
- gpt-6.1-terra minus gpt-6.2-sol — 1.361 [0.863, 1.706] (3 tasks)

Projected full run including forecasts — 29,069,160 tokens

[Secondary analysis excluding cached input](uncached/report.md)
