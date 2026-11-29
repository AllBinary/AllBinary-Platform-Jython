# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.platform.graphics.PlatformBitmapBaseFactory import PlatformBitmapBaseFactory


@java_inherited_overloads
class OpenGLBitmapFactory(PlatformBitmapBaseFactory):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("ARGB_8888", None)

    def _init_fields(self):
        from ab.android.graphics.Bitmap import Bitmap
        self.ARGB_8888 = OpenGLBitmapConfig(Bitmap.Config.ARGB_8888)

    def __init__(self):
        OpenGLBitmapFactory._java_defaults(self)
        super(OpenGLBitmapFactory, self).__init__()
        OpenGLBitmapFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OpenGLBitmapFactory.instance
    

    def createBitmap_j3(self, width, height, config):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        from ab.android.graphics.Bitmap import Bitmap
        return OpenGLBitmap(Bitmap.createBitmap(width, height, config.bitmapConfig))
    

    # throws IOException
    def decodeStream(self, inputStream):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        from ab.java.io.InputStream import InputStream
        from ab.android.graphics.BitmapFactory import BitmapFactory
        return OpenGLBitmap(BitmapFactory.decodeStream(inputStream))
    

    def createBitmap_j1(self, image):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase
        from ab.org.microemu.android.device.AndroidImageInterface import AndroidImageInterface
        return OpenGLBitmap((image).getBitmap())

    def createBitmap(self, *args):
        implementation = OpenGLBitmapFactory.__dict__.get("createBitmap_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLBitmapFactory)(*args)
        return super(OpenGLBitmapFactory, self).createBitmap(*args)
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from android.graphics.Bitmap import Bitmap
# from android.graphics.BitmapFactory import BitmapFactory
# from java.io.IOException import IOException
# from org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase
# from org.microemu.android.device.AndroidImageInterface import AndroidImageInterface
from ab.org.allbinary.graphics.OpenGLBitmapConfig import OpenGLBitmapConfig


def _OpenGLBitmapFactory_instance():
    return OpenGLBitmapFactory()

lazy_static(OpenGLBitmapFactory, "instance", _OpenGLBitmapFactory_instance)

