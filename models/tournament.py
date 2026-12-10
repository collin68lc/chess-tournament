import uuid
import json
import random
from pathlib import Path
from models.player import Player
from models.round import Round
from models.match import Match


class Tournament:
    """A chess tournament with a location, dates, rounds and registered players."""

    DATA_FILE = Path("data/tournaments/tournaments.json")

    def __init__(
            self, name, location, start_date, end_date,
            number_of_rounds=4, description="", tournament_id=None
    ):
        self.name = name
        self.location = location
        self.start_date = start_date
        self.end_date = end_date
        self.number_of_rounds = number_of_rounds
        self.description = description
        self.id = tournament_id or str(uuid.uuid4())
        self.current_round_number = 0
        self.rounds = []
        self.players = []

    def add_player(self, player):
        """Add a player to the tournament."""
        self.players.append(player)

    def add_round(self, round_):
        """Add a round to the tournament."""
        self.rounds.append(round_)

    def to_dict(self):
        """Convert the tournament to a dictionary."""
        players_ids = []
        for player in self.players:
            players_ids.append(player.id)
        rounds_data = []
        for round_ in self.rounds:
            rounds_data.append(round_.to_dict())
        return {
            "id": self.id, "name": self.name, "location": self.location,
            "start_date": self.start_date, "end_date": self.end_date,
            "number_of_rounds": self.number_of_rounds,
            "current_round_number": self.current_round_number,
            "description": self.description, "players": players_ids,
            "rounds": rounds_data,
        }

    @classmethod
    def from_dict(cls, data):
        """Create a tournament from a dictionary."""
        tournament_create = cls(
            data["name"], data["location"], data["start_date"], data["end_date"],
            data["number_of_rounds"], data["description"], data["id"]
        )
        tournament_create.current_round_number = data["current_round_number"]
        for players_id in data["players"]:
            player = Player.get_by_id(players_id)
            tournament_create.add_player(player)
        for round_data in data["rounds"]:
            round_ = Round.from_dict(round_data)
            tournament_create.add_round(round_)
        return tournament_create

    @classmethod
    def load_all(cls):
        """Return the list stored in the file, or an empty list."""
        if not cls.DATA_FILE.exists():
            return []
        with open(cls.DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self):
        """Save tournaments to the JSON file."""
        tournaments = self.load_all()
        for index, item in enumerate(tournaments):
            if item["id"] == self.id:
                tournaments[index] = self.to_dict()
                break
        else:
            tournaments.append(self.to_dict())
        self.DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(self.DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tournaments, f, indent=4, ensure_ascii=False)

    @classmethod
    def get_by_id(cls, tournament_id):
        """Return the tournament with this id, or None."""
        for item in cls.load_all():
            if item["id"] == tournament_id:
                return cls.from_dict(item)
        return None

    def get_score(self, player):
        """Return the total points of a player in this tournament."""
        total = 0
        for round_ in self.rounds:
            for match in round_.matches:
                for result in match.match_result:
                    if result[0].id == player.id:
                        total += result[1]
        return total

    def get_played_pairs(self):
        """Return the set of pairs of player ids that already met."""
        already_played = set()
        for round_ in self.rounds:
            for match in round_.matches:
                player_1 = match.match_result[0][0]
                player_2 = match.match_result[1][0]
                already_played.add(frozenset((player_1.id, player_2.id)))
        return already_played

    def get_sorted_players(self):
        """Return a copy of the players, shuffled then sorted by score."""
        copy = list(self.players)
        random.shuffle(copy)
        return sorted(copy, key=lambda player: self.get_score(player), reverse=True)

    def find_opponent(self, player, others, already_played):
        """Return the first player that this player has not met yet, or None."""
        for other in others:
            if frozenset((player.id, other.id)) not in already_played:
                return other
        return None

    def make_pairs(self, players, already_played):
        """Return pairs of players, avoiding pairs that already met."""
        remaining = list(players)
        pairs = []
        while remaining:
            first = remaining.pop(0)
            partner = self.find_opponent(first, remaining, already_played)
            if partner is None:
                partner = remaining[0]
            remaining.remove(partner)
            pairs.append((first, partner))
        return pairs

    def create_next_round(self):
        """Create the next round with the players and return it."""
        pairs = self.make_pairs(self.get_sorted_players(), self.get_played_pairs())
        round_ = Round("Round " + str(len(self.rounds) + 1))
        for player_1, player_2 in pairs:
            round_.add_match(Match(player_1, player_2))
        self.add_round(round_)
        self.current_round_number += 1
        return round_

    @classmethod
    def get_all(cls):
        """Return all tournaments as object."""
        objects = []
        for data in cls.load_all():
            objects.append(cls.from_dict(data))
        return objects

    def __str__(self):
        """Return the tournament name and place."""
        return f"{self.name} ({self.location}) ({self.start_date})"
    
    def find_open_round(self):
        """Return the last round without an end time, or None."""
        for round_ in self.rounds:
            if round_.end_time is None:
                return round_
        return None


if __name__ == "__main__":
    p1 = Player("Carlsen", "Magnus", "30/11/1990", "AB12345")
    p2 = Player("Petit", "Maurice", "24/08/1994", "AB56789")
    t = Tournament("test", "Lyon", "26/11/2026", "27/11/2026", 1, "essai")
    t.add_player(p1)
    t.add_player(p2)
    t.add_round(Round("Round 1"))
    p1.save()
    p2.save()
    t.save()
    retrouve = Tournament.get_by_id(t.id)
    print(len(retrouve.players))
    copie = Tournament.from_dict(t.to_dict())
    print(copie.id == t.id, len(copie.players), len(copie.rounds))
    m = Match(p1, p2)
    m.set_winner(p1)
    r = Round("Round 1")
    r.add_match(m)
    t.add_round(r)
    print(t.get_score(p1), t.get_score(p2))    # 1 0
    print(t.get_played_pairs() == {frozenset((p1.id, p2.id))})    # True
    print([str(p) for p in t.get_sorted_players()])
    pairs = t.make_pairs(t.get_sorted_players(), t.get_played_pairs())
    print([(str(a), str(b)) for a, b in pairs])
    new_round = t.create_next_round()
    print(new_round.name, len(new_round.matches), t.current_round_number)
    print([t.name for t in Tournament.get_all()])
    print([str(p) for p in Player.get_all()])
    print([str(t) for t in Tournament.get_all()])
