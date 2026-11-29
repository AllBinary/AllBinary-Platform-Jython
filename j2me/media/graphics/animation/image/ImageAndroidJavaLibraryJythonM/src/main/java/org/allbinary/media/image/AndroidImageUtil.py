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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AndroidImageUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return AndroidImageUtil.instance
    

    def paintBitmap(self, bitmap, originalBitmap, paint):
        from ab.android.graphics.Bitmap import Bitmap
        from ab.android.graphics.Canvas import Canvas
        from ab.android.graphics.Color import Color
        from ab.android.graphics.Paint import Paint
        bitmap.eraseColor(Color.TRANSPARENT)
        canvas = Canvas()
        canvas.setBitmap(bitmap)
        canvas.drawBitmap(originalBitmap, 0.0, 0.0, paint)
    

    def paint(self, image, originalImage, paint):
        from ab.android.graphics.Canvas import Canvas
        from ab.android.graphics.Color import Color
        from ab.android.graphics.Paint import Paint
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.android.device.AndroidImageInterface import AndroidImageInterface
        androidImage = image
        androidImage.getBitmap().eraseColor(Color.TRANSPARENT)
        canvas = androidImage.getCanvas()
        originalAndroidImage = originalImage
        canvas.drawBitmap(originalAndroidImage.getBitmap(), 0.0, 0.0, paint)
    

    def rotate(self, image, originalImage, matrix, paint):
        from ab.android.graphics.Canvas import Canvas
        from ab.android.graphics.Color import Color
        from ab.android.graphics.Matrix import Matrix
        from ab.android.graphics.Paint import Paint
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.android.device.AndroidImageInterface import AndroidImageInterface
        androidImage = image
        androidImage.getBitmap().eraseColor(Color.TRANSPARENT)
        canvas = androidImage.getCanvas()
        canvas.concat(matrix)
        originalAndroidImage = originalImage
        canvas.drawBitmap(originalAndroidImage.getBitmap(), 0.0, 0.0, paint)
# from android.graphics.Bitmap import Bitmap
# from android.graphics.Canvas import Canvas
# from android.graphics.Color import Color
# from android.graphics.Matrix import Matrix
# from android.graphics.Paint import Paint
# from javax.microedition.lcdui.Image import Image
# from org.microemu.android.device.AndroidImageInterface import AndroidImageInterface


def _AndroidImageUtil_instance():
    return AndroidImageUtil()

lazy_static(AndroidImageUtil, "instance", _AndroidImageUtil_instance)

