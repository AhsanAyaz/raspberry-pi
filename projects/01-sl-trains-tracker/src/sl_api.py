"""
SL API Client for Real-time Train Departures
Handles communication with SL Realtidsinformation 4 API
"""

import requests
import logging
from datetime import datetime
from typing import List, Dict, Optional
from dateutil import parser


class SLAPIClient:
    """Client for SL (Storstockholms Lokaltrafik) Real-time API"""

    BASE_URL = "https://api.sl.se/api2/realtimedeparturesV4.json"

    def __init__(self, api_key: str):
        """
        Initialize SL API client

        Args:
            api_key: Your Trafiklab API key for SL Realtidsinformation 4
        """
        self.api_key = api_key
        self.logger = logging.getLogger(__name__)
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'RaspberryPi-TrainTracker/1.0'
        })

    def get_departures(
        self,
        site_id: int,
        time_window: int = 60,
        transport_mode: str = "train"
    ) -> Optional[Dict]:
        """
        Get real-time departures for a station

        Args:
            site_id: Station site ID (e.g., 1415 for Barkarby)
            time_window: Minutes to look ahead (max 60)
            transport_mode: Type of transport (train, bus, metro, tram, ship)

        Returns:
            Dictionary with departure data or None on error
        """
        params = {
            'key': self.api_key,
            'siteid': site_id,
            'timewindow': min(time_window, 60)
        }

        try:
            self.logger.debug(f"Fetching departures for site {site_id}")
            response = self.session.get(
                self.BASE_URL,
                params=params,
                timeout=10
            )

            response.raise_for_status()
            data = response.json()

            # Check for API errors
            if 'StatusCode' in data and data['StatusCode'] != 0:
                self.logger.error(
                    f"SL API error {data['StatusCode']}: {data.get('Message', 'Unknown error')}"
                )
                return None

            return data

        except requests.exceptions.Timeout:
            self.logger.error("Request to SL API timed out")
            return None
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error fetching SL data: {e}")
            return None
        except ValueError as e:
            self.logger.error(f"Error parsing JSON response: {e}")
            return None

    def parse_trains(
        self,
        data: Dict,
        line_filter: Optional[List[str]] = None,
        direction_filter: Optional[List[str]] = None,
        exclude_destinations: Optional[List[str]] = None
    ) -> List[Dict]:
        """
        Parse train departures from API response

        Args:
            data: Raw API response data
            line_filter: Only include these line numbers (None = all)
            direction_filter: Only include these directions (None = all)
            exclude_destinations: Exclude these destinations

        Returns:
            List of train departure dictionaries
        """
        if not data or 'ResponseData' not in data:
            return []

        trains = []
        response_data = data['ResponseData']

        # Trains can be in 'Trains' or 'Metros' depending on the line
        train_data = response_data.get('Trains', [])

        for train in train_data:
            # Apply filters
            if line_filter and train.get('LineNumber') not in line_filter:
                continue

            if direction_filter and str(train.get('JourneyDirection')) not in direction_filter:
                continue

            destination = train.get('Destination', '')
            if exclude_destinations:
                if any(excl.lower() in destination.lower() for excl in exclude_destinations):
                    continue

            # Calculate minutes until departure
            display_time = train.get('DisplayTime', '')
            minutes_away = self._parse_display_time(display_time)

            trains.append({
                'line': train.get('LineNumber', 'Unknown'),
                'destination': destination,
                'display_time': display_time,
                'minutes_away': minutes_away,
                'direction': train.get('JourneyDirection', 0),
                'expected': train.get('ExpectedDateTime', ''),
                'time_tabelled': train.get('TimeTabledDateTime', ''),
                'deviations': train.get('Deviations', [])
            })

        # Sort by minutes away
        trains.sort(key=lambda x: x['minutes_away'] if x['minutes_away'] is not None else 999)

        return trains

    def _parse_display_time(self, display_time: str) -> Optional[int]:
        """
        Parse SL's display time format to minutes

        Args:
            display_time: String like "Nu", "3 min", "12:45"

        Returns:
            Minutes until departure or None if not parseable
        """
        if not display_time:
            return None

        display_time = display_time.strip().lower()

        # "Nu" means now
        if display_time == "nu":
            return 0

        # "X min" format
        if "min" in display_time:
            try:
                return int(display_time.split()[0])
            except (ValueError, IndexError):
                return None

        # Time format "HH:MM"
        if ":" in display_time:
            try:
                now = datetime.now()
                time_parts = display_time.split(":")
                hour = int(time_parts[0])
                minute = int(time_parts[1])

                departure_time = now.replace(hour=hour, minute=minute, second=0)

                # Handle midnight crossing
                if departure_time < now:
                    return None

                delta = departure_time - now
                return int(delta.total_seconds() / 60)
            except (ValueError, IndexError):
                return None

        return None

    def get_next_trains(
        self,
        site_id: int,
        time_window: int = 60,
        line_filter: Optional[List[str]] = None,
        direction_filter: Optional[List[str]] = None,
        exclude_destinations: Optional[List[str]] = None,
        limit: int = 10
    ) -> List[Dict]:
        """
        Get next trains with filtering

        Args:
            site_id: Station site ID
            time_window: Minutes to look ahead
            line_filter: Filter by line numbers
            direction_filter: Filter by direction
            exclude_destinations: Exclude destinations
            limit: Maximum number of trains to return

        Returns:
            List of next trains
        """
        data = self.get_departures(site_id, time_window)
        if not data:
            return []

        trains = self.parse_trains(
            data,
            line_filter,
            direction_filter,
            exclude_destinations
        )

        return trains[:limit]


if __name__ == "__main__":
    # Simple test
    import sys

    logging.basicConfig(level=logging.DEBUG)

    if len(sys.argv) < 2:
        print("Usage: python sl_api.py <API_KEY> [SITE_ID]")
        sys.exit(1)

    api_key = sys.argv[1]
    site_id = int(sys.argv[2]) if len(sys.argv) > 2 else 1415

    client = SLAPIClient(api_key)
    trains = client.get_next_trains(site_id)

    print(f"\n🚆 Next trains from station {site_id}:\n")
    for i, train in enumerate(trains, 1):
        print(f"{i}. Line {train['line']} to {train['destination']}")
        print(f"   Departure: {train['display_time']}")
        if train['minutes_away'] is not None:
            print(f"   ({train['minutes_away']} minutes)")
        print()
