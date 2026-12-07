import sqlite3


def show_menu():
    print("1. Show all games")
    print("2. Search for a game")
    print("3. Sort by rating")
    print("0. Exit")

def get_games():
    conn = sqlite3.connect('games.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM games")
    games = cursor.fetchall()
    conn.close()
    return games

def search_game():
    title = input("Enter title:")
    
    conn = sqlite3.connect('games.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM games WHERE title LIKE ?", ('%' + title + '%',))
    results = cursor.fetchall()
    conn.close()
    return results

def sort_rating():
    conn = sqlite3.connect('games.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM games ORDER BY rating DESC")
    sorted_games = cursor.fetchall()
    conn.close()
    return sorted_games

def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")
        
        match choice:
            case '1':
                # Code to show all games
                games = get_games()
                for game in games:
                    print(f"{game[1]} / {game[2]} / {game[5]}")
            case '2':
                # Code to search for a game
                results = search_game()
                if results:
                    for game in results:
                        print(f"{game[1]} / {game[2]} / {game[5]}")
                else:
                    print("No games found.")
                    print()
            case '3':
                # Code to sort games by rating
                sorted_games = sort_rating()
                for game in sorted_games:
                    print(f"{game[1]} / {game[2]} / {game[5]} / {game[6]}")
            case '0':
                print("Exiting the program.")
                break
            case _:
                print("Invalid option. Please try again.")
                print()

main()  