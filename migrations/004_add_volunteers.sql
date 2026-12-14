create table volunteers (
    id serial primary key,
    name text not null,
    shift text not null
);

alter table volunteers add column phone text;
