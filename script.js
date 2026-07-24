async function addBook()
{
    let book=document.getElementById("bookName").value;
    let author=document.getElementById("author").value;
    let category=document.getElementById("category").value;

    if (book==="")
    {
        alert ("Please enter a book name");
        return;
    }

    await fetch ("/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            book_name:book, author: author, category:category
        })
    });
    alert("Book added successfully!!!")
    document.getElementById("bookName").value="";
    document.getElementById("author").value="";
    document.getElementById("category").value="";
    loadBook();
}

async function loadBook() {
    let response =await fetch("/books");
    let data = await response.json();
    let list = document.getElementById("bookList");
    list.innerHTML ="";
    if (data.length===0){
        list.innerHTML= "<p>No books available</p>";
        return;
    }
 

    data.forEach(book => {
        let li = document.createElement("li");
        li.innerHTML="<div class='book-info'><b class='book-title'>" + book.book_name + "</b><span class='book-meta'>" + book.author + " | <br>" + book.category +  "</span></div>";

        let btn = document.createElement("button");
        btn.textContent="Delete";
        btn.className="delete";
        btn.onclick = async function () {
            await fetch("/delete", {
                method:"POST",
                headers:{
                    "Content-Type":"application/json"
                },
                body:JSON.stringify({book_id:book.book_id})
            });
            loadBook();
            
        };
        
        li.appendChild(btn);
        let editBtn=document.createElement("button");
editBtn.textContent="Edit";
editBtn.className="edit";
editBtn.onclick=async function (){
    let newName=prompt ("Enter new book name: ",book.book_name);
    let newAuthor=prompt ("Enter new author: ",book.author);
    let newCategory=prompt ("Enter new Category: ",book.category);
    if(newName){
        await fetch("/update",{
            method: "POST",
            headers:{
                "Content-type": "application/json"
            },
            body:JSON.stringify({
                book_id:book.book_id,
                book_name:newName,
                author:newAuthor,
                category:newCategory
            })
        });
        alert("Book updated successfully!");
        loadBook();       
    } 
};
li.appendChild(editBtn)

        list.appendChild(li);
    });
    
}

function searchBook(){
    let input=document
    .getElementById("search")
    .value
    .toLowerCase();
    let books=
    document.querySelectorAll("#bookList li");

    books.forEach(book => {
        if
    (book.textContent.toLowerCase().includes(input)){
        book.style.display="";
    }else{
        book.style.display="none";
    }
    });
}

async function loadBorrow() {
    let response = await fetch("/allborrows");
    let data = await response.json();
    let table = document.getElementById("borrowTable");
    data.forEach(function(b){
        let row=table.insertRow();
        let badgeColor = b.status === "borrowed"?"#fef3c7": "d1fae5";
        let textcolor = b.status === "borrowed"?"#92400e": "#065f46";
        let badge = "<span style='padding:4px 10px;border-radius:12px;font-weight:bold;background:" + badgeColor + ";color:" + textcolor + ";'>" + b.status + "</span>";
        row.innerHTML="<td>" + b.borrow_id + "</td>" +
        "<td>" + b.username + "</td>" +
        "<td>" + b.book_name + "</td>" +
        "<td>" + new Date(b.borrow_date).toLocaleDateString() + "</td>" +
        "<td>" + badge + "</td>";
    });
}

async function loadDashboard(){
    let response = await fetch("/dashboard");
    let data = await response.json();
    document.getElementById("totalBooks").textContent=data.total_books;
    document.getElementById("totalStudents").textContent=data.total_students;
    document.getElementById("totalBorrowed").textContent=data.total_borrowed;
    document.getElementById("totalAvailable").textContent=data.available;
    
}

async function loadQuote(){
    let res = await fetch("/quote");
    let data = await res.json();
    document.getElementById("quoteText").textContent = data.quote_text ? "\u201c" + data.quote_text + "\u201D" : "No quote posted yet.";
    document.getElementById("quoteAttribution").textContent = data.author ? "\u2014" + data.author + (data.book_name ? "," + data.book_name: ""):"";   
}

async function postQuote(){
    let text = document.getElementById("quoteInputText").value;
    let author = document.getElementById("quoteInputAuthor").value;
    let book = document.getElementById("quoteInputBook").value;
    if(text === ""){
        alert("Please enter a quote");
        return;
    }
    await fetch("/quote",{
        method: "POST",
        headers: {"content-Type": "application/json"},
        body: JSON.stringify({quote_text: text, author: author, book_name: book})
    });
    alert("Quote posted");
    document.getElementById("quoteInputText").value = "";
    document.getElementById("quoteInputAuthor").value = "";
    document.getElementById("quoteInputBook").value = "";
    loadQuote();
}

async function loadAllReviews() {
    let response = await fetch("/allreviews");
    let data = await response.json();
    let container = document.getElementById("allReviewsList");
    if(!container) return;
    container.innerHTML="";
    if(data.length === 0){
        container.innerHTML = "<'p style='color:#888;font-size;13px;'>No reviews yet</p>";
        return;
    }
    data.forEach(function(r) {
        let stars = "";
        for(let i=0; i<r.rating;i++) stars +="&#9733";
        let card = document.createElement("div");
        card.style.background = "f9f9f9";
        card.style.borderRadius="8px";
        card.style.padding = "10px";
        card.style.marginBottom="10px";
        card.style.borderLeft = "3px solid #e94560";
        card.style.textAlign = "left";
        card.innerHTML = "<b style='color:#1a1a2e; font-size:13px'>Bookname: " + r.book_name+"</b><br>"+
        "<span style='color:#888;font-size:11px;'>ID: " + r.username + "</span><br>" +
        "<span style='color:gold;'>" + stars + "</span><br>" +
        "<p style='font-size:13px;color:#444;margin:5px 0 0 0;'>" + r.review + "</p>";
        container.appendChild(card);
    });
    }

    async function submitReview(book_id){
        let review = document.getElementById("review-" + book_id).value;
        let rating = document.getElementById("rating-" + book_id).value;
        if(review === ""){
            alert("Please write a review");
            return;
        }
    await fetch("/add_review",{
        method: "POST",
        headers:{"Content-Type": "application/json"},
        body: JSON.stringify({book_id:book.book_id, review:review, rating:rating})
    });
    alert("Review submitted");
    loadAllReviews();
    }
    
    
    window.onload=function(){
    loadBook();
    loadDashboard();
    loadAllReviews();
    loadQuote();
    if(this.document.getElementById("borrowTable")){
        loadBorrow();
    }
};