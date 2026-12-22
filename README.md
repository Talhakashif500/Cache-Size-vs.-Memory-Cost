# CacheWise — Cache Size vs. Memory Cost

Interactive offline calculus project for Project 2. Open `index.html` in a modern browser; no server or external packages are required.

## Project split
- Student A: analytic optimization, second derivative test, forward/central finite differences, gradient descent.
- Student B: memory-use integration, left/right Riemann sums, GB-hour billing, leak interpretation.

## Models and verified results
Cache cost: `C(s)=50e^(-0.1s)+0.8s`.
- `C'(s)=-5e^(-0.1s)+0.8`; setting it to zero gives `s*=-10 ln(0.16)=18.3287 GB`.
- `C''(s)=0.5e^(-0.1s)>0`, so the stationary point is a minimum.
- `C(s*)=22.6607` cost units per request.

Memory: `m(t)=64+32sin(pi*t/12)+0.5t`, for 0 to 24 hours.
- Integral: `1536 + 768/pi + 144 = 1924.4620 GB-hours`.
- Average memory: `80.1859 GB`.
- The leak contributes `integral(0.5t,0,24)=144 GB-hours`. Without the leak, the daily total is `1780.4620 GB-hours`. The leak does not double the total within the specified 24 hours.
- Demonstration tariff: `$0.02 per GB-hour`; daily bill ≈ `$38.49`. This is an assumption, not a provider quote.

## Numerical methods
The application compares forward and central differences with the exact derivative, runs gradient descent with a selectable learning rate, and compares left/right Riemann sums for selectable interval counts. The absolute difference between left and right sums is shown as the requested error estimate.

## Assumptions and limitations
The cost model is a simplified cost index. Cache size is treated as continuous for differentiation, although deployed cache capacity may be discrete. Memory usage is a deterministic simulated profile, not production telemetry. Actual cloud prices and memory billing rules vary by provider.

## Git and submission
Initialize a repository, add both students as contributors, and make commits showing each student's work. Include report derivations, screenshots/graphs from the application, numerical error analysis, at least five unit tests, and an engineering recommendation.