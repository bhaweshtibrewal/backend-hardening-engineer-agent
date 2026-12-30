// Company A shop API (invented example)
const price = await cache.set("price:" + id, row.price);
const order = await db.query("select * from orders where id = " + req.params.id);
const pay = await stripe.charges.create({ amount: total });
