# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals



# Shares image operations between the SWT and OpenGL implementations. 
class SwtOpenGLESImageBridge(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def addImage(util, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
        return util.addImage(image)
    

    @staticmethod
    def isCustomScaling(util, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil
        return util.isCustomScaling(image)
    

    @staticmethod
    def getOpenGLESImage(image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        return image
    

    @staticmethod
    def getBitmapImage(image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        return image.openGLBitmap.getImage()
    

    @staticmethod
    def asImage(image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        return image
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil


