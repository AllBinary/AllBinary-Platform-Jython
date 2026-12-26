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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MirrorImageUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.imageUtil = ImageUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return MirrorImageUtil.instance
    

    def __init__(self):
        MirrorImageUtil._init_fields(self)
    

    @java_hints(bufferedImage="BufferedImage", verticle="bool", horizontal="bool")
    def getImage(self, bufferedImage, verticle, horizontal):
        self.logUtil.putF("Starting", self, "getImage")
        newBufferedImage = self.imageUtil.create(bufferedImage.getWidth(None), bufferedImage.getHeight(None))
        g = newBufferedImage.createGraphics()
        if verticle:
            tx = AffineTransform.getScaleInstance(1, -1)
            tx.translate(0, -bufferedImage.getHeight(None))
            op = AffineTransformOp(tx, AffineTransformOp.TYPE_NEAREST_NEIGHBOR)
            bufferedImage = op.filter(bufferedImage, None)
        if horizontal:
            tx = AffineTransform.getScaleInstance(-1, 1)
            tx.translate(-bufferedImage.getWidth(None), 0)
            op = AffineTransformOp(tx, AffineTransformOp.TYPE_NEAREST_NEIGHBOR)
            bufferedImage = op.filter(bufferedImage, None)
        g.drawImage(bufferedImage, 0, 0, bufferedImage.getWidth(None), bufferedImage.getHeight(None), None)
        g.dispose()
        return newBufferedImage
    

    @java_hints(bufferedImage="BufferedImage", verticle="bool", horizontal="bool")
    def getImages(self, bufferedImage, verticle, horizontal):
        width = bufferedImage.getWidth()
        height = bufferedImage.getHeight()
        cellHeight = height
        cellWidth = height
        numberOfFramesPerOrientation = java_idiv(width, cellWidth)
        numberOfFrames = numberOfFramesPerOrientation
        if verticle:
            numberOfFrames = (_jw if [_jw for _jw in (numberOfFrames * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if horizontal:
            numberOfFrames = (_jw if [_jw for _jw in (numberOfFrames * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.logUtil.putF("numberOfFramesPerOrientation: " + unicode(numberOfFramesPerOrientation) + " numberOfFrames: " + unicode(numberOfFrames), self, "getImages")
        bufferedImageArray = [None] * (numberOfFrames)
        y = 0
        for index in range(0, numberOfFramesPerOrientation):
            x = (_jw if [_jw for _jw in (index * cellWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            bufferedImageArray[index] = bufferedImage.getSubimage(x, y, cellWidth, cellHeight)
        for index in range(0, numberOfFramesPerOrientation):
            bufferedImageArray[index + numberOfFramesPerOrientation] = self.getImage(bufferedImageArray[index], verticle, horizontal)
        return bufferedImageArray
# from java.awt.Graphics2D import Graphics2D
# from java.awt.geom.AffineTransform import AffineTransform
# from java.awt.image.AffineTransformOp import AffineTransformOp
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
from ab.org.allbinary.media.image.ImageUtil import ImageUtil


def _MirrorImageUtil_instance():
    return MirrorImageUtil()

lazy_static(MirrorImageUtil, "instance", _MirrorImageUtil_instance)

