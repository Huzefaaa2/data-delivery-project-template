# Create the source tables

[create_tables.sql](create_tables.sql) defines the store directory, versioned point-of-sale events and daily Finance totals. Amounts use integer cents so that Finance can reconcile to the cent. The event table accepts repeated deliveries so the transformation can handle them explicitly.

[Run the full example](../README.md)
