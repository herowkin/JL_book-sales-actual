from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_connection

app = Flask(__name__)
app.secret_key = "change_me_for_presentation"  # you can change this


@app.route("/")
def home():
    # Default to book list page
    return redirect(url_for("book_list"))


# ------------------- BOOKS (Task 1) -------------------

@app.route("/books/register", methods=["GET", "POST"])
def book_register():
    if request.method == "POST":
        isbn = request.form.get("isbn")
        title = request.form.get("title")
        pubdate = request.form.get("pubdate")      # 'YYYY-MM-DD'
        pubid = request.form.get("pubid")
        cost = request.form.get("cost")
        retail = request.form.get("retail")
        discount = request.form.get("discount")
        category = request.form.get("category")

        try:
            conn = get_connection()
            cur = conn.cursor()
            # calls sp_Book_register in Oracle
            cur.callproc("sp_Book_register", [
                isbn,
                title,
                pubdate,
                pubid,
                cost,
                retail,
                discount,
                category
            ])
            conn.commit()
            flash("Book registered successfully.", "success")
        except Exception as e:
            flash(f"Error registering book: {e}", "danger")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass

        return redirect(url_for("book_register"))

    return render_template("book_register.html")


@app.route("/books", methods=["GET", "POST"])
def book_list():
    if request.method == "POST":
        isbn = request.form.get("isbn")
        cost = request.form.get("cost")
        retail = request.form.get("retail")
        category = request.form.get("category")

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                """
                UPDATE jl_books
                SET cost = :cost,
                    retail = :retail,
                    category = :category
                WHERE isbn = :isbn
                """,
                {"cost": cost, "retail": retail, "category": category, "isbn": isbn}
            )
            conn.commit()
            flash("Book updated successfully.", "success")
        except Exception as e:
            flash(f"Error updating book: {e}", "danger")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass

        return redirect(url_for("book_list"))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT isbn, title, pubdate, pubid, cost, retail, discount, category
        FROM jl_books
        ORDER BY title
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return render_template("book_list.html", books=rows)


# ------------------- AUTHORS (Author Main Menu) -------------------

@app.route("/authors/register", methods=["GET", "POST"])
def author_register():
    if request.method == "POST":
        authorid = request.form.get("authorid")
        lname = request.form.get("lname")
        fname = request.form.get("fname")

        try:
            conn = get_connection()
            cur = conn.cursor()
            # Call stored procedure sp_Author_register
            cur.callproc("sp_Author_register", [
                authorid,
                lname,
                fname
            ])
            conn.commit()
            flash("Author registered successfully.", "success")
        except Exception as e:
            flash(f"Error registering author: {e}", "danger")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass

        return redirect(url_for("author_register"))

    return render_template("author_register.html")


@app.route("/authors", methods=["GET", "POST"])
def author_list():
    if request.method == "POST":
        authorid = request.form.get("authorid")
        lname = request.form.get("lname")
        fname = request.form.get("fname")

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                """
                UPDATE jl_author
                SET lname = :lname,
                    fname = :fname
                WHERE authorid = :authorid
                """,
                {"lname": lname, "fname": fname, "authorid": authorid}
            )
            conn.commit()
            flash("Author updated successfully.", "success")
        except Exception as e:
            flash(f"Error updating author: {e}", "danger")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass

        return redirect(url_for("author_list"))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT authorid, lname, fname
        FROM jl_author
        ORDER BY lname, fname
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return render_template("author_list.html", authors=rows)


# ------------------- CLIENTS (Client Main Menu) -------------------

@app.route("/clients/register", methods=["GET", "POST"])
def client_register():
    if request.method == "POST":

        customerid = request.form.get("customerid")
        lastname   = request.form.get("lastname")
        firstname  = request.form.get("firstname")
        address    = request.form.get("address")
        city       = request.form.get("city")
        state      = request.form.get("state")
        zip_code   = request.form.get("zip")
        referred   = request.form.get("referred")
        region     = request.form.get("region")
        email      = request.form.get("email")

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.callproc("sp_Client_register", [
                customerid, lastname, firstname, address,
                city, state, zip_code, referred, region, email
            ])
            conn.commit()
            flash("Client registered successfully.", "success")
        except Exception as e:
            flash(f"Error registering client: {e}", "danger")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass

        return redirect(url_for("client_register"))

    return render_template("client_register.html")


@app.route("/clients", methods=["GET", "POST"])
def client_list():
    if request.method == "POST":
        customerid = request.form.get("customerid")
        lastname   = request.form.get("lastname")
        firstname  = request.form.get("firstname")
        address    = request.form.get("address")
        city       = request.form.get("city")
        state      = request.form.get("state")
        zip_code   = request.form.get("zip")
        referred   = request.form.get("referred")
        region     = request.form.get("region")
        email      = request.form.get("email")

        try:
            conn = get_connection()
            cur = conn.cursor()
            cur.execute(
                """
                UPDATE jl_customers
                SET lastname = :lastname,
                    firstname = :firstname,
                    address = :address,
                    city = :city,
                    state = :state,
                    zip = :zip,
                    referred = :referred,
                    region = :region,
                    email = :email
                WHERE "CUSTOMER#" = :customerid
                """,
                {
                    "lastname": lastname,
                    "firstname": firstname,
                    "address": address,
                    "city": city,
                    "state": state,
                    "zip": zip_code,
                    "referred": referred,
                    "region": region,
                    "email": email,
                    "customerid": customerid
                }
            )
            conn.commit()
            flash("Client updated successfully.", "success")
        except Exception as e:
            flash(f"Error updating client: {e}", "danger")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass

        return redirect(url_for("client_list"))

    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT "CUSTOMER#", lastname, firstname, address,
               city, state, zip, referred, region, email
        FROM jl_customers
        ORDER BY lastname, firstname
    """)
    rows = cur.fetchall()
    cur.close()
    conn.close()

    return render_template("client_list.html", clients=rows)


# ------------------- ASSIGN AUTHOR TO BOOK (Task 2-2) -------------------

@app.route("/assign-author", methods=["GET", "POST"])
def assign_author():
    if request.method == "POST":
        isbn = request.form.get("isbn")
        authorid = request.form.get("authorid")

        try:
            conn = get_connection()
            cur = conn.cursor()
            # Call the procedure we created in Oracle
            cur.callproc("sp_Assign_author_to_book", [
                isbn,
                authorid
            ])
            conn.commit()
            flash(f"Author {authorid} assigned to book {isbn}.", "success")
        except Exception as e:
            flash(f"Error assigning author to book: {e}", "danger")
        finally:
            try:
                cur.close()
                conn.close()
            except:
                pass

        return redirect(url_for("assign_author"))

    # GET: load all books and all authors for dropdowns
    conn = get_connection()
    cur = conn.cursor()

    # books: isbn + title (only those whose ISBN fits JL_BOOKAUTHOR.ISBN)
    cur.execute("""
        SELECT isbn, title
        FROM jl_books
        WHERE LENGTH(isbn) <= 10
        ORDER BY title
    """)
    books = cur.fetchall()

    # authors: authorid + lname + fname
    cur.execute("""
        SELECT authorid, lname, fname
        FROM jl_author
        ORDER BY lname, fname
    """)
    authors = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("assign_author.html", books=books, authors=authors)


if __name__ == "__main__":
    app.run(debug=True)
