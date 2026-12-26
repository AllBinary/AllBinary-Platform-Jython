# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Shares image operations between the SWT and OpenGL implementations. 
class SwtOpenGLESImageBridge(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(util="OpenGLUtil", image="Image")
    def addImage(util, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
        return util.addImage(image)
    

    @staticmethod
    @java_hints(util="OpenGLESImageExclusionUtil", image="Image")
    def isCustomScaling(util, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil
        return util.isCustomScaling(image)
    

    @staticmethod
    @java_hints(image="Image")
    def getOpenGLESImage(image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        return image
    

    @staticmethod
    @java_hints(image="OpenGLESImage")
    def getBitmapImage(image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        return image.openGLBitmap.getImage()
    

    @staticmethod
    @java_hints(image="OpenGLESImage")
    def asImage(image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        return image
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil


