Last updated: 2026-12-05

# مكتبة pyfftw للغة APL

مكتبة pyfftw للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyfftw`.

## التثبيت

```
عمار مكتبة تحميل pyfftw
```

أو من داخل مشروعك:

```apl
استورد pyfftw
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyfftw`، فلازم تكون متسطبة:

```
pip install pyFFTW
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 62، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفتو_بيفتو_FFTW` | `pyfftw.pyfftw.FFTW` | دالة |
| `بيفتو_بيفتو_FFTW_جلب_اوتبوت_اري` | `pyfftw.pyfftw.FFTW.get_output_array` | دالة |
| `بيفتو_بيفتو_FFTW_جلب_ينبوت_اري` | `pyfftw.pyfftw.FFTW.get_input_array` | دالة |
| `بيفتو_بيفتو_FFTW_حدّث_اريس` | `pyfftw.pyfftw.FFTW.update_arrays` | دالة |
| `بيفتو_بيفتو_FFTW_يكسيكوت` | `pyfftw.pyfftw.FFTW.execute` | دالة |
| `بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ديسابل` | `pyfftw.interfaces.cache.disable` | دالة |
| `بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ذاكرة_مؤقتة_خطأ` | `pyfftw.interfaces.cache.CacheError` | دالة |
| `بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ضبط_كيباليف_وقت` | `pyfftw.interfaces.cache.set_keepalive_time` | دالة |
| `بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_هل_ينابليد` | `pyfftw.interfaces.cache.is_enabled` | دالة |
| `بيفتو_ينتيرفاسيس_ذاكرة_مؤقتة_ينابل` | `pyfftw.interfaces.cache.enable` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_دست` | `pyfftw.interfaces.scipy_fft.dst` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_دستن` | `pyfftw.interfaces.scipy_fft.dstn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_دكت` | `pyfftw.interfaces.scipy_fft.dct` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_دكتن` | `pyfftw.interfaces.scipy_fft.dctn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_رفت` | `pyfftw.interfaces.scipy_fft.rfft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_رفت_2` | `pyfftw.interfaces.scipy_fft.rfft2` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_رفتن` | `pyfftw.interfaces.scipy_fft.rfftn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_فت` | `pyfftw.interfaces.scipy_fft.fft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_فت_2` | `pyfftw.interfaces.scipy_fft.fft2` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_فتن` | `pyfftw.interfaces.scipy_fft.fftn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_هفت` | `pyfftw.interfaces.scipy_fft.hfft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يدست` | `pyfftw.interfaces.scipy_fft.idst` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يدستن` | `pyfftw.interfaces.scipy_fft.idstn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يدكت` | `pyfftw.interfaces.scipy_fft.idct` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يدكتن` | `pyfftw.interfaces.scipy_fft.idctn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يرفت` | `pyfftw.interfaces.scipy_fft.irfft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يرفت_2` | `pyfftw.interfaces.scipy_fft.irfft2` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يرفتن` | `pyfftw.interfaces.scipy_fft.irfftn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يفت` | `pyfftw.interfaces.scipy_fft.ifft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يفت_2` | `pyfftw.interfaces.scipy_fft.ifft2` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يفتن` | `pyfftw.interfaces.scipy_fft.ifftn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فت_يهفت` | `pyfftw.interfaces.scipy_fft.ihfft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_دست` | `pyfftw.interfaces.scipy_fftpack.dst` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_دستن` | `pyfftw.interfaces.scipy_fftpack.dstn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_دكت` | `pyfftw.interfaces.scipy_fftpack.dct` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_دكتن` | `pyfftw.interfaces.scipy_fftpack.dctn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_رفت` | `pyfftw.interfaces.scipy_fftpack.rfft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_فت` | `pyfftw.interfaces.scipy_fftpack.fft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_فت_2` | `pyfftw.interfaces.scipy_fftpack.fft2` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_فتن` | `pyfftw.interfaces.scipy_fftpack.fftn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يدست` | `pyfftw.interfaces.scipy_fftpack.idst` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يدستن` | `pyfftw.interfaces.scipy_fftpack.idstn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يدكت` | `pyfftw.interfaces.scipy_fftpack.idct` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يدكتن` | `pyfftw.interfaces.scipy_fftpack.idctn` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يرفت` | `pyfftw.interfaces.scipy_fftpack.irfft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يفت` | `pyfftw.interfaces.scipy_fftpack.ifft` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يفت_2` | `pyfftw.interfaces.scipy_fftpack.ifft2` | دالة |
| `بيفتو_ينتيرفاسيس_سيبي_فتباك_يفتن` | `pyfftw.interfaces.scipy_fftpack.ifftn` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_رفت` | `pyfftw.interfaces.numpy_fft.rfft` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_رفت_2` | `pyfftw.interfaces.numpy_fft.rfft2` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_رفتن` | `pyfftw.interfaces.numpy_fft.rfftn` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_فت` | `pyfftw.interfaces.numpy_fft.fft` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_فت_2` | `pyfftw.interfaces.numpy_fft.fft2` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_فتن` | `pyfftw.interfaces.numpy_fft.fftn` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_هفت` | `pyfftw.interfaces.numpy_fft.hfft` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_يرفت` | `pyfftw.interfaces.numpy_fft.irfft` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_يرفت_2` | `pyfftw.interfaces.numpy_fft.irfft2` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_يرفتن` | `pyfftw.interfaces.numpy_fft.irfftn` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_يفت` | `pyfftw.interfaces.numpy_fft.ifft` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_يفت_2` | `pyfftw.interfaces.numpy_fft.ifft2` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_يفتن` | `pyfftw.interfaces.numpy_fft.ifftn` | دالة |
| `بيفتو_ينتيرفاسيس_نومبي_فت_يهفت` | `pyfftw.interfaces.numpy_fft.ihfft` | دالة |
| `بيفتو_إعداد_NUM_ثريدس` | `pyfftw.config.NUM_THREADS` | ثابت |
| `بيفتو_إعداد_بلانير_يفورت` | `pyfftw.config.PLANNER_EFFORT` | ثابت |
