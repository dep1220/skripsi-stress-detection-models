import os
import shutil
from pathlib import Path

def merge_fear_sad_to_depresi():
    """
    Menggabungkan fear dan sad menjadi 'depresi'.
    Label lain tetap seperti aslinya.
    
    Input: data_wajah_gambar_final/
    Output: data_wajah_gambar_3label/
    """
    
    print("=" * 70)
    print("MERGE: Fear + Sad → Depresi")
    print("=" * 70)
    
    # Path - gunakan lokasi script sebagai base
    script_dir = Path(__file__).parent
    source_path = script_dir / 'data_wajah_gambar_final'
    output_path = script_dir / 'data_wajah_gambar_3label'
    
    print(f"\n📂 Working directory: {script_dir.absolute()}")
    print(f"📥 Input folder: {source_path.name}")
    print(f"📤 Output folder: {output_path.name}")
    
    # Cek apakah folder source ada
    if not source_path.exists():
        print(f"\n❌ Error: Folder '{source_path}' tidak ditemukan!")
        return
    
    # Buat folder output (hapus dulu jika sudah ada)
    if output_path.exists():
        print(f"\n⚠️  Folder '{output_path}' sudah ada, menghapus...")
        shutil.rmtree(output_path)
    
    output_path.mkdir(exist_ok=True)
    print(f"✓ Folder '{output_path}' dibuat\n")
    
    # Semua label di source
    all_labels = sorted([d.name for d in source_path.iterdir() if d.is_dir()])
    
    # Label yang akan digabungkan ke 'depresi'
    labels_to_merge = ['fear', 'sad']
    
    # Label yang tetap (selain yang di-merge)
    labels_keep = [label for label in all_labels if label not in labels_to_merge]
    
    print(f"📋 Labels di source: {all_labels}")
    print(f"🔄 Labels yang akan digabung ke 'depresi': {labels_to_merge}")
    print(f"✓ Labels yang tetap: {labels_keep}\n")
    print("-" * 70)
    
    # Summary counters
    summary = {}
    
    # ========================================================================
    # STEP 1: Gabungkan fear, sad → depresi
    # ========================================================================
    print("\n📁 MERGING: fear + sad → depresi")
    print("-" * 70)
    
    depresi_output_path = output_path / 'depresi'
    depresi_output_path.mkdir(exist_ok=True)
    
    depresi_total = 0
    
    for label in labels_to_merge:
        source_label_path = source_path / label
        
        if source_label_path.exists():
            files = [f for f in source_label_path.glob('*') if f.is_file()]
            
            # Copy semua file
            copied = 0
            for file in files:
                try:
                    dest_file = depresi_output_path / file.name
                    
                    # Jika file sudah ada, tambahkan prefix label
                    if dest_file.exists():
                        dest_file = depresi_output_path / f"{label}_{file.name}"
                    
                    shutil.copy2(str(file), str(dest_file))
                    depresi_total += 1
                    copied += 1
                except Exception as e:
                    print(f"  ⚠️  Error copying {file.name}: {e}")
                    continue
            
            print(f"  {label:10s}: {copied:6d} files")
        else:
            print(f"  {label:10s}: ⚠️  Folder tidak ditemukan")
    
    print(f"  {'DEPRESI':10s}: {depresi_total:6d} files total")
    summary['depresi'] = depresi_total
    
    # ========================================================================
    # STEP 2: Copy label lainnya
    # ========================================================================
    print("\n📁 COPYING: Label lainnya")
    print("-" * 70)
    
    for label in labels_keep:
        source_label_path = source_path / label
        output_label_path = output_path / label
        
        if source_label_path.exists():
            output_label_path.mkdir(exist_ok=True)
            
            files = [f for f in source_label_path.glob('*') if f.is_file()]
            
            # Copy semua file
            copied = 0
            for file in files:
                try:
                    dest_file = output_label_path / file.name
                    shutil.copy2(str(file), str(dest_file))
                    copied += 1
                except Exception as e:
                    print(f"  ⚠️  Error copying {file.name}: {e}")
                    continue
            
            print(f"  {label:10s}: {copied:6d} files")
            summary[label] = copied
        else:
            print(f"  {label:10s}: ⚠️  Folder tidak ditemukan")
            summary[label] = 0
    
    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "=" * 70)
    print("📊 SUMMARY HASIL MERGE")
    print("=" * 70)
    
    # Urutkan label untuk tampilan
    final_labels = sorted(summary.keys())
    
    for label in final_labels:
        count = summary.get(label, 0)
        print(f"  {label:15s}: {count:6d} files")
    
    total_all = sum(summary.values())
    print("-" * 70)
    print(f"  {'TOTAL':15s}: {total_all:6d} files")
    
    print("\n" + "=" * 70)
    print(f"✅ MERGE COMPLETED!")
    print(f"📂 Data tersimpan di: {output_path.absolute()}")
    print("=" * 70)
    
    # Info pengurangan label
    print("\n📝 Catatan:")
    print(f"  • Label awal: {len(all_labels)} ({', '.join(all_labels)})")
    print(f"  • Label akhir: {len(final_labels)} ({', '.join(final_labels)})")
    print(f"  • Pengurangan: {len(all_labels) - len(final_labels)} label")
    print(f"\n🎯 Label akhir untuk klasifikasi: {', '.join(final_labels).upper()}")


def verify_3label_folder():
    """
    Verifikasi struktur folder 3label.
    """
    
    print("\n" + "=" * 70)
    print("🔍 VERIFIKASI FOLDER 3LABEL")
    print("=" * 70)
    
    # Path
    script_dir = Path(__file__).parent
    output_path = script_dir / 'data_wajah_gambar_3label'
    
    if not output_path.exists():
        print(f"\n❌ Folder '{output_path}' belum ada!")
        print("Jalankan fungsi merge_fear_sad_to_depresi() terlebih dahulu.")
        return
    
    print(f"\n📂 Struktur folder: {output_path}\n")
    print("-" * 70)
    
    total_files = 0
    
    for label_folder in sorted(output_path.iterdir()):
        if label_folder.is_dir():
            file_count = len([f for f in label_folder.glob('*') if f.is_file()])
            print(f"  {label_folder.name:15s}: {file_count:6d} files")
            total_files += file_count
    
    print("-" * 70)
    print(f"  {'TOTAL':15s}: {total_files:6d} files")
    print("=" * 70)


if __name__ == "__main__":
    # Gabungkan fear + sad → depresi
    merge_fear_sad_to_depresi()
    
    # Verifikasi hasil 3label
    verify_3label_folder()
