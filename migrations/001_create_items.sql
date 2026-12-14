create table items (
    id serial primary key,
    name text not null,
    unit text not null default 'each'
);
