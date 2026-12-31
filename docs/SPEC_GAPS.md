<!-- AUTO-GENERATED from spec/openapi.json by tools/generate.py. Do not edit by hand. -->
# Spec gaps found while generating the SDK

These response fields are listed as `required` in `spec/openapi.json`, but the spec's own response
example for the operation omits them. The SDK types them as optional so `res.data["field"]` is not
advertised as always present. Fix the example or the `required` list in the spec, regenerate, and
the field becomes required again.

| Type | Field | Operation |
|---|---|---|
| `BookingRoomsResponse` | `catalogue_from_graphql` | `POST /v1/ota/booking/rooms` |
| `BookingRoomsResponse` | `collection_id` | `POST /v1/ota/booking/rooms` |
| `BookingRoomsResponse` | `observed_at` | `POST /v1/ota/booking/rooms` |
| `BookingRoomsResponse` | `rendered` | `POST /v1/ota/booking/rooms` |
| `FlightsReturnResponse` | `warnings` | `POST /v1/serp/google_flights_return` |
| `FlightsSearchResponse` | `warnings` | `POST /v1/serp/google_flights` |
| `HotelsRoomsResponse` | `collection_id` | `POST /v1/ota/hotels/rooms` |
| `HotelsRoomsResponse` | `observed_at` | `POST /v1/ota/hotels/rooms` |
| `OffersResponse` | `egress_geo_locked_ok` | `POST /v1/offers` |
| `OffersResponse` | `price_insights_market_verified` | `POST /v1/offers` |
| `TrivagoResponse` | `resolved` | `POST /v1/ota/trivago` |
