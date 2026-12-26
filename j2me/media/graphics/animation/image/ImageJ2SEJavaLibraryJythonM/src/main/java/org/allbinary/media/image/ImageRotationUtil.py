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
        self.imageJ2SERotationUtil = ImageJ2SERotationUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ImageRotationUtil.instance
    

    def __init__(self):
        ImageRotationUtil._init_fields(self)
    

    @java_hints(originalImage="Image", image="Image", totalAngle="int")
    def rotateImage(self, originalImage, image, totalAngle):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.microemu.device.j2se.J2SEImmutableImage import J2SEImmutableImage
        from ab.org.microemu.device.j2se.J2SEMutableImage import J2SEMutableImage
        if java_predicate(image, "isMutable"):
            j2seImage = image
            newBufferedImage = j2seImage.getImage()
            originalAwtImage = None
            if java_predicate(originalImage, "isMutable"):
                originalJ2SEImage = originalImage
                originalAwtImage = originalJ2SEImage.getImage()
            else:
                originalJ2SEImage = originalImage
                originalAwtImage = originalJ2SEImage.getImage()
            self.imageJ2SERotationUtil.rotateImage(originalAwtImage, newBufferedImage, totalAngle)
        else:
            PreLogUtil.putOE("Not Mutable", self, "getRotatedImage", Exception())
    

    # throws Exception
    @java_hints(originalImage="Image", rotationInDegrees="int")
    def createRotatedImage(self, originalImage, rotationInDegrees):
        from ab.org.allbinary.media.image.ImageCreationUtil import ImageCreationUtil
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.j2se.J2SEImmutableImage import J2SEImmutableImage
        from ab.org.microemu.device.j2se.J2SEMutableImage import J2SEMutableImage
        image = ImageCreationUtil.getInstance().createImageWH(originalImage.getWidth(), originalImage.getHeight())
        if java_predicate(image, "isMutable"):
            originalAwtImage = None
            if java_predicate(originalImage, "isMutable"):
                originalJ2SEImage = originalImage
                originalAwtImage = originalJ2SEImage.getImage()
            else:
                originalJ2SEImage = originalImage
                originalAwtImage = originalJ2SEImage.getImage()
            j2seImage = image
            newBufferedImage = j2seImage.getImage()
            bufferedImage = self.imageJ2SERotationUtil.createRotatedImage(originalAwtImage, newBufferedImage, rotationInDegrees)
            return image
        else:
            raise Exception("Not Mutable")
# from java.awt.image.BufferedImage import BufferedImage
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.microemu.device.j2se.J2SEImmutableImage import J2SEImmutableImage
# from org.microemu.device.j2se.J2SEMutableImage import J2SEMutableImage
from ab.org.allbinary.media.image.ImageJ2SERotationUtil import ImageJ2SERotationUtil


def _ImageRotationUtil_instance():
    return ImageRotationUtil()

lazy_static(ImageRotationUtil, "instance", _ImageRotationUtil_instance)

