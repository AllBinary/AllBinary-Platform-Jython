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
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.ARGB_8888 = OpenGLBitmapConfig(NullUtil.getInstance().NULL_OBJECT)

    def __init__(self):
        OpenGLBitmapFactory._java_defaults(self)
        super(OpenGLBitmapFactory, self).__init__()
        OpenGLBitmapFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return OpenGLBitmapFactory.instance
    

    def createBitmap_j3(self, width, height, config):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return OpenGLBitmap(NullUtil.getInstance().NULL_OBJECT)
    

    # throws IOException
    def decodeStream(self, inputStream):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.NullUtil import NullUtil
        return OpenGLBitmap(NullUtil.getInstance().NULL_OBJECT)
    

    def createBitmap_j1(self, image):
        from ab.org.allbinary.graphics.OpenGLBitmap import OpenGLBitmap
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase
        return OpenGLBitmap(NullUtil.getInstance().NULL_OBJECT)

    def createBitmap(self, *args):
        implementation = OpenGLBitmapFactory.__dict__.get("createBitmap_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, OpenGLBitmapFactory)(*args)
        return super(OpenGLBitmapFactory, self).createBitmap(*args)
# from java.io.IOException import IOException
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.platform.graphics.PlatformBitmapBase import PlatformBitmapBase
from ab.org.allbinary.graphics.OpenGLBitmapConfig import OpenGLBitmapConfig


def _OpenGLBitmapFactory_instance():
    return OpenGLBitmapFactory()

lazy_static(OpenGLBitmapFactory, "instance", _OpenGLBitmapFactory_instance)

