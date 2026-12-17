# Forecasts compared with uncached usage

The original forecasts target total tokens. This sensitivity check subtracts cached input from both execution and forecasting usage. It does not measure billing or direct forecasts of uncached usage.

Only accepted solutions with valid forecasts enter accuracy metrics. Lower absolute log error is better. Ratios below one indicate underestimation.

|Model|Level|Passed / attempts|Valid forecasts|Scored|Median absolute log error|Median absolute % error|Median ratio|Within 25%|Within 2×|Spearman|80% coverage|Median overhead|Global baseline log error|Level baseline log error|Median max/min actual|
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|gpt-6-luna|all|3/3|3|3|0.606|45.4%|0.546|33.3%|100.0%|0.5|33.3%|328.3%|0.086|NA|NA|
|gpt-6-luna|easy|1/1|1|1|0.679|49.3%|0.507|0.0%|100.0%|NA|0.0%|342.5%|0.086|NA|NA|
|gpt-6-luna|medium|1/1|1|1|0.211|19.0%|0.81|100.0%|100.0%|NA|100.0%|328.3%|0.023|NA|NA|
|gpt-6-luna|hard|1/1|1|1|0.606|45.4%|0.546|0.0%|100.0%|NA|0.0%|302.2%|0.106|NA|NA|
|gpt-6.1-terra|all|3/3|3|3|0.672|95.8%|1.958|0.0%|66.7%|-0.5|33.3%|402.5%|0.544|NA|NA|
|gpt-6.1-terra|easy|1/1|1|1|0.672|95.8%|1.958|0.0%|100.0%|NA|100.0%|402.5%|0.259|NA|NA|
|gpt-6.1-terra|medium|1/1|1|1|1.943|597.9%|6.979|0.0%|0.0%|NA|0.0%|1094.5%|1.087|NA|NA|
|gpt-6.1-terra|hard|1/1|1|1|0.652|92.0%|1.92|0.0%|100.0%|NA|0.0%|343.8%|0.544|NA|NA|
|gpt-6.2-sol|all|3/3|3|3|2.436|1043.1%|11.431|0.0%|0.0%|0.5|0.0%|332.6%|0.072|NA|NA|
|gpt-6.2-sol|easy|1/1|1|1|2.436|1043.1%|11.431|0.0%|0.0%|NA|0.0%|355.6%|0.078|NA|NA|
|gpt-6.2-sol|medium|1/1|1|1|2.022|655.5%|7.555|0.0%|0.0%|NA|0.0%|332.6%|0.003|NA|NA|
|gpt-6.2-sol|hard|1/1|1|1|2.49|1106.6%|12.066|0.0%|0.0%|NA|0.0%|323.2%|0.072|NA|NA|

## Paired median log error differences with 95% task bootstrap intervals

- gpt-6-luna minus global_error — 0.519 [0.189, 0.592] (3 tasks)
- gpt-6-luna minus level_error — insufficient tasks
- gpt-6.1-terra minus global_error — 0.128 [0.108, 0.856] (3 tasks)
- gpt-6.1-terra minus level_error — insufficient tasks
- gpt-6.2-sol minus global_error — 2.364 [2.019, 2.418] (3 tasks)
- gpt-6.2-sol minus level_error — insufficient tasks
- gpt-6-luna minus gpt-6.1-terra — -0.067 [-1.732, 0.006] (3 tasks)
- gpt-6-luna minus gpt-6.2-sol — -1.831 [-1.885, -1.758] (3 tasks)
- gpt-6.1-terra minus gpt-6.2-sol — -1.764 [-1.838, -0.079] (3 tasks)

Projected full run including forecasts — 4,628,940 tokens
