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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageCompleteUtil(object):
    instance = None

    def _init_fields(self):
        self.ISREADY = "isReady"
        self.COMPLETE = "Image loading complete for: "

    def __init__(self):
        ImageCompleteUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ImageCompleteUtil.instance
    

    # throws Exception
    def waitForImage(self, image, name):
        from ab.javax.microedition.lcdui.Image import Image
        pass
    

    # throws Exception
    def isReady(self, image, name, timeDelayHelper):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.CoreImage import CoreImage
        playnImage = image
        playnCoreImage = playnImage.getImage()
        if not (java_predicate(playnCoreImage, "isReady")) or playnCoreImage.width() + playnCoreImage.height() <= 0:
            self.handleTimeout(name)
            return False
        if not (java_predicate(image, "isReady")):
            image.init(image.getImage())
            if not (java_predicate(image, "isReady")):
                PreLogUtil.put("Waiting for Not Ready Image: " + image.getName(), self, self.ISREADY)
        commonStrings = CommonStrings.getInstance()
        PreLogUtil.put(self.COMPLETE + image.getName(), self, commonStrings.SUCCESS)
        return True
    

    # throws Exception
    def handleTimeout(self, name):
        pass
    

    # throws Exception
    def waitForAll(self):
        pass
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.microemu.device.playn.PlaynImage import PlaynImage
# from playn.core.CoreImage import CoreImage


def _ImageCompleteUtil_instance():
    return ImageCompleteUtil()

lazy_static(ImageCompleteUtil, "instance", _ImageCompleteUtil_instance)

