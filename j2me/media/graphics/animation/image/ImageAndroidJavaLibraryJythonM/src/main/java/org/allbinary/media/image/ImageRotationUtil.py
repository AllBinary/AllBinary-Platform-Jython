# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageRotationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.android.graphics.Matrix import Matrix
        self.matrix = Matrix()
        self.anchor = Anchor.TOP_LEFT
    

    @staticmethod
    def getInstance():
        return ImageRotationUtil.instance
    

    def __init__(self):
        ImageRotationUtil._init_fields(self)
    

    # throws Exception
    @java_hints(originalImage="Image", rotationInDegrees="int")
    def createRotatedImage(self, originalImage, rotationInDegrees):
        from ab.org.allbinary.media.image.ImageCreationUtil import ImageCreationUtil
        from ab.javax.microedition.lcdui.Image import Image
        from ab.android.graphics.Bitmap import Bitmap
        from ab.android.graphics.Canvas import Canvas
        from ab.org.microemu.android.device.AndroidImageInterface import AndroidImageInterface
        image = ImageCreationUtil.getInstance().createImageWH(originalImage.getWidth(), originalImage.getHeight())
        if java_predicate(image, "isMutable"):
            bitmap = (image).getBitmap()
            width = bitmap.getWidth()
            height = bitmap.getHeight()
            self.matrix.setRotate(float(rotationInDegrees), float((int(width) >> (int(1) & 31))), float((int(height) >> (int(1) & 31))))
            canvas = (image).getCanvas()
            canvas.concat(self.matrix)
            image.getGraphics().drawImage(originalImage, 0, 0, self.anchor)
            return image
        else:
            raise Exception("Not Mutable")
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.Anchor import Anchor
# from android.graphics.Bitmap import Bitmap
# from android.graphics.Canvas import Canvas
# from android.graphics.Matrix import Matrix
# from org.microemu.android.device.AndroidImageInterface import AndroidImageInterface


def _ImageRotationUtil_instance():
    return ImageRotationUtil()

lazy_static(ImageRotationUtil, "instance", _ImageRotationUtil_instance)

