from locust import HttpUser, task, between

class EventsUser(HttpUser):
    # Mimic human "thinking" time between 1 and 2 seconds
    wait_time = between(1, 2)
    
    # Pre-define headers to save resources
    headers = {"Content-Type": "application/json"}

    @task(3)  # Weighting: This task runs 3x more often than others
    def view_events(self):
        # Using 'name' groups all variations of this URL into one row in the UI
        with self.client.get(
            "/events?user=locust_user", 
            name="/events", 
            headers=self.headers,
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Failed with status: {response.status_code}")

    @task(1)
    def check_health(self):
        self.client.get("/health", name="Health Check")