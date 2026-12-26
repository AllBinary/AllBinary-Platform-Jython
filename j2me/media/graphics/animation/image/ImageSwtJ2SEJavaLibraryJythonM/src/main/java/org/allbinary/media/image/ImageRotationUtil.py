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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageRotationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        self.imageSwtRotationUtil = ImageSwtRotationUtil.getInstance()
        self.features = Features.getInstance()
    

    @staticmethod
    def getInstance():
        return ImageRotationUtil.instance
    

    def __init__(self):
        ImageRotationUtil._init_fields(self)
    

    @java_hints(originalImage="Image", image="Image", totalAngle="int")
    def rotateImage(self, originalImage, image, totalAngle):
        from ab.org.allbinary.media.image.SwtOpenGLESImageBridge import SwtOpenGLESImageBridge
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        originalImage2 = originalImage
        if self.features.isFeature(OpenGLFeatureFactory.getInstance().OPENGL):
            if image.getType() >= OpenGLESImage.TYPE:
                openGLESImage = SwtOpenGLESImageBridge.getOpenGLESImage(image)
                openGLESImage.openGLESImageProperties.angle = totalAngle
                return
            else:
                PreLogUtil.put("OpenGL but image is: " + java_str(image) + " type: " + java_str(image.getType()), self, "rotateImage")
        originalSwtImage = (originalImage2.getImage())
        gc = None
        copySwtImage = None
        if java_predicate(image, "isMutable"):
            swtImage = image
            copySwtImage = swtImage.getImage()
            gc = swtImage.getGc()
            self.imageSwtRotationUtil.rotateImage(originalSwtImage, copySwtImage, gc, totalAngle)
        else:
            PreLogUtil.put("No rotation for: " + (_js if [_js for _js in (unicode(image),)][0] is not None else "null"), self, "rotateImage")
    

    # throws Exception
    @java_hints(originalImage="Image", rotationInDegrees="int")
    def createRotatedImage(self, originalImage, rotationInDegrees):
        from ab.javax.microedition.lcdui.Image import Image
        return originalImage
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.eclipse.swt.graphics.GC import GC
# from org.microemu.device.swt.SwtImmutableImage import SwtImmutableImage
# from org.microemu.device.swt.SwtMutableImage import SwtMutableImage
from ab.org.allbinary.media.image.ImageSwtRotationUtil import ImageSwtRotationUtil


def _ImageRotationUtil_instance():
    return ImageRotationUtil()

lazy_static(ImageRotationUtil, "instance", _ImageRotationUtil_instance)

