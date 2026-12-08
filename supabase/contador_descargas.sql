-- Contador de descargas de Bolsillo Claro (pagina descargar.html)
-- Ejecutar una vez en Supabase > SQL Editor.
create table if not exists public.contador_descargas (
  id int primary key default 1 check (id = 1),
  total bigint not null default 0
);
insert into public.contador_descargas (id, total) values (1, 0) on conflict (id) do nothing;
alter table public.contador_descargas enable row level security;  -- sin politicas: solo se toca por las funciones

create or replace function public.total_descargas() returns bigint
language sql security definer set search_path = public as
$$ select total from public.contador_descargas where id = 1 $$;

create or replace function public.registrar_descarga() returns bigint
language sql security definer set search_path = public as
$$ update public.contador_descargas set total = total + 1 where id = 1 returning total $$;

grant execute on function public.total_descargas() to anon, authenticated;
grant execute on function public.registrar_descarga() to anon, authenticated;
