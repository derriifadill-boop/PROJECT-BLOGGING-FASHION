# apps/core/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Kategori, Artikel, Album
from .forms import KategoriForm, ArtikelForm
from django.contrib.auth.models import User, Group
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q

def home_view(request):
    latest_artikels = Artikel.objects.filter().select_related('kategori', 'penulis').order_by('-created_at')[:6]
    context = {
        'latest_artikels': latest_artikels,
    }
    return render(request, 'core/home.html', context)

def about_view(request):
    return render(request, 'core/about.html')

def contact_view(request):
    return render(request, 'core/contact.html')

def galeri_list_view(request):
    albums = Album.objects.all().prefetch_related('fotos')
    return render(request, 'core/galeri_list.html', {'albums': albums})

def galeri_detail_view(request, slug):
    album = get_object_or_404(Album, slug=slug)
    fotos = album.fotos.all()
    return render(request, 'core/galeri_detail.html', {'album': album, 'fotos': fotos})

@login_required(login_url='login')
def dashboard_view(request):
    # Kalo user member atau gak punya grup, redirect ke dashboard member
    if request.user.groups.filter(name='Member').exists():
        return redirect('dashboard_member')
    elif not request.user.groups.exists():
        member_group = Group.objects.get(name='Member')
        request.user.groups.add(member_group)
        return redirect('dashboard_member')
    
    # Admin & Editor lanjut ke sini
    context = {
        'sections': ['Kategori', 'Artikel', 'Galery', 'Users'],
        'stats': {
            'kategori': Kategori.objects.count(),
            'artikel': Artikel.objects.count(),
            'galery': Album.objects.count(),
            'users': User.objects.count(),
        }
    }
    return render(request, 'core/dashboard.html', context)

# ========== CRUD KATEGORI ==========
@login_required
def kategori_list(request):
    kategoris = Kategori.objects.all()
    return render(request, 'core/kategori_list.html', {'kategoris': kategoris})

@login_required
def kategori_create(request):
    if request.method == 'POST':
        form = KategoriForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Kategori berhasil ditambahkan!')
            return redirect('kategori_list')
        else:
            messages.error(request, '❌ Gagal menambahkan kategori. Periksa kembali data Anda!')
    else:
        form = KategoriForm()
    return render(request, 'core/kategori_form.html', {'form': form, 'title': 'Tambah Kategori'})

@login_required
def kategori_edit(request, pk):
    kategori = get_object_or_404(Kategori, pk=pk)
    if request.method == 'POST':
        form = KategoriForm(request.POST, instance=kategori)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Kategori berhasil diupdate!')
            return redirect('kategori_list')
        else:
            messages.error(request, '❌ Gagal mengupdate kategori. Periksa kembali data Anda!')
    else:
        form = KategoriForm(instance=kategori)
    return render(request, 'core/kategori_form.html', {'form': form, 'title': 'Edit Kategori'})

@login_required
def kategori_delete(request, pk):
    kategori = get_object_or_404(Kategori, pk=pk)
    if request.method == 'POST':
        try:
            kategori.delete()
            messages.success(request, '✅ Kategori berhasil dihapus!')
        except Exception as e:
            messages.error(request, f'❌ Gagal menghapus kategori: {str(e)}')
        return redirect('kategori_list')
    return render(request, 'core/kategori_confirm_delete.html', {'kategori': kategori})

# ========== CRUD ARTIKEL ==========
@login_required
def artikel_list(request):
    # Kalo Member, cuma liat artikel sendiri
    if request.user.groups.filter(name='Member').exists():
        artikels = Artikel.objects.filter(penulis=request.user).select_related('kategori', 'penulis')
    else:
        artikels = Artikel.objects.all().select_related('kategori', 'penulis')
    return render(request, 'core/artikel_list.html', {'artikels': artikels})

@login_required
def artikel_create(request):
    if request.method == 'POST':
        form = ArtikelForm(request.POST, request.FILES)
        if form.is_valid():
            artikel = form.save(commit=False)
            artikel.penulis = request.user
            artikel.save()
            messages.success(request, '✅ Artikel berhasil ditambahkan!')
            return redirect('artikel_list')
        else:
            messages.error(request, '❌ Gagal menambahkan artikel. Periksa kembali data Anda!')
    else:
        form = ArtikelForm()
    return render(request, 'core/artikel_form.html', {'form': form, 'title': 'Tambah Artikel'})

@login_required
def artikel_edit(request, pk):
    artikel = get_object_or_404(Artikel, pk=pk)
    
    # CEK: Kalo Member, cuma boleh edit artikel sendiri
    if request.user.groups.filter(name='Member').exists() and artikel.penulis != request.user:
        messages.error(request, '❌ Anda tidak memiliki akses untuk mengedit artikel ini!')
        return redirect('artikel_list')
    
    if request.method == 'POST':
        form = ArtikelForm(request.POST, request.FILES, instance=artikel)
        if form.is_valid():
            form.save()
            messages.success(request, '✅ Artikel berhasil diupdate!')
            return redirect('artikel_list')
        else:
            messages.error(request, '❌ Gagal mengupdate artikel. Periksa kembali data Anda!')
    else:
        form = ArtikelForm(instance=artikel)
    return render(request, 'core/artikel_form.html', {'form': form, 'title': 'Edit Artikel'})

@login_required
def artikel_delete(request, pk):
    artikel = get_object_or_404(Artikel, pk=pk)
    
    # CEK: Kalo Member, cuma boleh hapus artikel sendiri
    if request.user.groups.filter(name='Member').exists() and artikel.penulis != request.user:
        messages.error(request, '❌ Anda tidak memiliki akses untuk menghapus artikel ini!')
        return redirect('artikel_list')
    
    if request.method == 'POST':
        try:
            artikel.delete()
            messages.success(request, '✅ Artikel berhasil dihapus!')
        except Exception as e:
            messages.error(request, f'❌ Gagal menghapus artikel: {str(e)}')
        return redirect('artikel_list')
    return render(request, 'core/artikel_confirm_delete.html', {'artikel': artikel})

# ========== DASHBOARD MEMBER (Khusus user biasa) ==========
@login_required
def dashboard_member_view(request):
    # Cuma user dengan grup Member yang bisa akses
    if not request.user.groups.filter(name='Member').exists():
        return redirect('dashboard')  # Redirect ke dashboard admin kalo bukan Member
    
    artikels = Artikel.objects.filter(penulis=request.user).select_related('kategori')
    
    context = {
        'artikels': artikels,
        'artikel_count': artikels.count(),
    }
    return render(request, 'core/dashboard2.html', context)

# ========== USER MANAGEMENT ==========
@login_required
def user_list_view(request):
    # Hanya Admin yang bisa akses user management
    if not request.user.groups.filter(name='Admin').exists():
        messages.error(request, '❌ Anda tidak memiliki akses ke halaman ini!')
        return redirect('dashboard')
    
    search_query = request.GET.get('search', '')
    if search_query:
        users = User.objects.filter(
            Q(username__icontains=search_query) | 
            Q(email__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query)
        ).order_by('-date_joined')
    else:
        users = User.objects.all().order_by('-date_joined')
    
    # Siapkan data grup untuk setiap user
    for user in users:
        user.user_groups = ', '.join([g.name for g in user.groups.all()])
    
    context = {
        'users': users,
        'search_query': search_query,
    }
    return render(request, 'core/user_list.html', context)

@login_required
def user_edit_view(request, pk):
    # Hanya Admin yang bisa akses
    if not request.user.groups.filter(name='Admin').exists():
        messages.error(request, '❌ Anda tidak memiliki akses ke halaman ini!')
        return redirect('dashboard')
    
    user_edit = get_object_or_404(User, pk=pk)
    
    if request.method == 'POST':
        # Ambil data dari form
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        is_staff = request.POST.get('is_staff') == 'on'
        is_active = request.POST.get('is_active') == 'on'
        
        # Ambil grup yang dipilih
        selected_groups = request.POST.getlist('groups')
        
        # Update user
        user_edit.email = email
        user_edit.first_name = first_name
        user_edit.last_name = last_name
        user_edit.is_staff = is_staff
        user_edit.is_active = is_active
        user_edit.save()
        
        # Update groups
        user_edit.groups.clear()
        for group_name in selected_groups:
            group = Group.objects.filter(name=group_name).first()
            if group:
                user_edit.groups.add(group)
        
        messages.success(request, f'✅ User "{user_edit.username}" berhasil diupdate!')
        return redirect('user_list')
    
    # Ambil semua grup yang tersedia
    all_groups = Group.objects.all().values_list('name', flat=True)
    user_groups = list(user_edit.groups.all().values_list('name', flat=True))
    
    context = {
        'user_edit': user_edit,
        'all_groups': all_groups,
        'user_groups': user_groups,
    }
    return render(request, 'core/user_edit.html', context)

@login_required
def user_delete_view(request, pk):
    # Hanya Admin yang bisa akses
    if not request.user.groups.filter(name='Admin').exists():
        messages.error(request, '❌ Anda tidak memiliki akses!')
        return redirect('dashboard')
    
    user_delete = get_object_or_404(User, pk=pk)
    
    # Jangan biarkan admin menghapus diri sendiri
    if user_delete == request.user:
        messages.error(request, '❌ Anda tidak dapat menghapus akun sendiri!')
        return redirect('user_list')
    
    if request.method == 'POST':
        username = user_delete.username
        user_delete.delete()
        messages.success(request, f'✅ User "{username}" berhasil dihapus!')
        return redirect('user_list')
    
    return render(request, 'core/user_confirm_delete.html', {'user_delete': user_delete})