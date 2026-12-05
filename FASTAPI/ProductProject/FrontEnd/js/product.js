// ---------------------------------------
// FastAPI URL
// ---------------------------------------

const API_URL = "/api/products";

// ---------------------------------------
// GET ALL PRODUCTS
// ---------------------------------------

async function loadProducts() {

    try {

        const response =
            await fetch(API_URL);


        if (!response.ok) {

            throw new Error(
                "Failed to load products"
            );

        }


        const products =
            await response.json();


        displayProducts(products);

    }

    catch (error) {

        console.error(error);

        alert(
            "Unable to connect to Product API"
        );

    }

}


// ---------------------------------------
// DISPLAY PRODUCTS
// ---------------------------------------

function displayProducts(products) {

    const tableBody =
        document.getElementById(
            "productTableBody"
        );


    if (!tableBody) {

        return;

    }


    tableBody.innerHTML = "";


    products.forEach(product => {

        const row =
            document.createElement("tr");


        row.innerHTML = `

            <td>
                ${product.id}
            </td>

            <td>
                ${product.name}
            </td>

            <td>
                ₹${product.price}
            </td>

            <td>
                ${product.description}
            </td>

            <td>
                ${product.stock}
            </td>

            <td>

                <a
                    href="edit-product.html?id=${product.id}"
                    class="edit-button">

                    Edit

                </a>


                <button
                    class="delete-button"
                    onclick="deleteProduct(${product.id})">

                    Delete

                </button>

            </td>

        `;


        tableBody.appendChild(row);

    });

}


// ---------------------------------------
// ADD PRODUCT
// ---------------------------------------

const addForm =
    document.getElementById(
        "addProductForm"
    );


if (addForm) {

    addForm.addEventListener(
        "submit",
        async function(event) {

            event.preventDefault();


            const product = {

                name:
                    document.getElementById(
                        "name"
                    ).value,

                price:
                    Number(
                        document.getElementById(
                            "price"
                        ).value
                    ),

                description:
                    document.getElementById(
                        "description"
                    ).value,

                stock:
                    Number(
                        document.getElementById(
                            "stock"
                        ).value
                    )

            };


            try {

                const response =
                    await fetch(API_URL, {

                        method: "POST",

                        headers: {

                            "Content-Type":
                                "application/json"

                        },

                        body:
                            JSON.stringify(product)

                    });


                if (!response.ok) {

                    const error =
                        await response.json();

                    console.error(error);

                    alert(
                        "Failed to add product"
                    );

                    return;

                }


                alert(
                    "Product added successfully!"
                );


                window.location.href =
                    "index.html";

            }

            catch (error) {

                console.error(error);

                alert(
                    "Unable to connect to Product API"
                );

            }

        }
    );

}


// ---------------------------------------
// DELETE PRODUCT
// ---------------------------------------

async function deleteProduct(id) {

    const confirmDelete =
        confirm(
            "Are you sure you want to delete this product?"
        );


    if (!confirmDelete) {

        return;

    }


    try {

        const response =
            await fetch(
                `${API_URL}/${id}`,
                {
                    method: "DELETE"
                }
            );


        if (!response.ok) {

            alert(
                "Failed to delete product"
            );

            return;

        }


        alert(
            "Product deleted successfully!"
        );


        loadProducts();

    }

    catch (error) {

        console.error(error);

        alert(
            "Unable to connect to Product API"
        );

    }

}


// ---------------------------------------
// LOAD PRODUCT FOR EDIT
// ---------------------------------------

async function loadProductForEdit() {

    const params =
        new URLSearchParams(
            window.location.search
        );


    const id =
        params.get("id");


    if (!id) {

        return;

    }


    try {

        const response =
            await fetch(
                `${API_URL}/${id}`
            );


        if (!response.ok) {

            throw new Error(
                "Product not found"
            );

        }


        const product =
            await response.json();


        document.getElementById(
            "name"
        ).value = product.name;


        document.getElementById(
            "price"
        ).value = product.price;


        document.getElementById(
            "description"
        ).value = product.description;


        document.getElementById(
            "stock"
        ).value = product.stock;

    }

    catch (error) {

        console.error(error);

        alert(
            "Unable to load product"
        );

    }

}


// ---------------------------------------
// UPDATE PRODUCT
// ---------------------------------------

const editForm =
    document.getElementById(
        "editProductForm"
    );


if (editForm) {

    loadProductForEdit();


    editForm.addEventListener(
        "submit",
        async function(event) {

            event.preventDefault();


            const params =
                new URLSearchParams(
                    window.location.search
                );


            const id =
                params.get("id");


            const product = {

                name:
                    document.getElementById(
                        "name"
                    ).value,

                price:
                    Number(
                        document.getElementById(
                            "price"
                        ).value
                    ),

                description:
                    document.getElementById(
                        "description"
                    ).value,

                stock:
                    Number(
                        document.getElementById(
                            "stock"
                        ).value
                    )

            };


            try {

                const response =
                    await fetch(
                        `${API_URL}/${id}`,
                        {

                            method: "PUT",

                            headers: {

                                "Content-Type":
                                    "application/json"

                            },

                            body:
                                JSON.stringify(product)

                        }
                    );


                if (!response.ok) {

                    alert(
                        "Failed to update product"
                    );

                    return;

                }


                alert(
                    "Product updated successfully!"
                );


                window.location.href =
                    "index.html";

            }

            catch (error) {

                console.error(error);

                alert(
                    "Unable to connect to Product API"
                );

            }

        }
    );

}


// ---------------------------------------
// SEARCH PRODUCTS
// ---------------------------------------

const searchInput =
    document.getElementById(
        "searchInput"
    );


if (searchInput) {

    searchInput.addEventListener(
        "input",
        async function() {

            const searchText =
                this.value.toLowerCase();


            const response =
                await fetch(API_URL);


            const products =
                await response.json();


            const filteredProducts =
                products.filter(product =>

                    product.name
                        .toLowerCase()
                        .includes(searchText)

                );


            displayProducts(
                filteredProducts
            );

        }
    );

}


// ---------------------------------------
// Load products on Home page
// ---------------------------------------

if (
    document.getElementById(
        "productTableBody"
    )
) {

    loadProducts();

}