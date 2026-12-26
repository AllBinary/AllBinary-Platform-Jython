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


class ImageCompleteUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.timeDelayHelper = TimeDelayHelper(18000)
        self.allTimeDelayHelper = TimeDelayHelper(120000)

    def __init__(self):
        ImageCompleteUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ImageCompleteUtil.instance
    

    # throws Exception
    @java_hints(image="Image", name="str")
    def waitForImage(self, image, name):
        from ab.javax.microedition.lcdui.Image import Image
        self.timeDelayHelper.setStartTime()
        self.waitForATime(image, name, self.timeDelayHelper)
    

    # throws Exception
    @java_hints(image="Image", name="str", timeDelayHelper="TimeDelayHelper")
    def isReady(self, image, name, timeDelayHelper):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        playnImage = image
        if not (java_predicate(playnImage.getImage(), "isReady")) and playnImage.getImage().width() + playnImage.getImage().height() == 0:
            if java_predicate(timeDelayHelper, "isTime"):
                raise Exception("isReady: Timeout Waiting or GameHtmlHasLoadedResourcesProcessor does not have this Image: " + (name if name is not None else "null"))
            return False
        return True
    

    # throws Exception
    @java_hints(image="Image", name="str", timeDelayHelper="TimeDelayHelper")
    def waitForATime(self, image, name, timeDelayHelper):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        playnImage = image
        while not (java_predicate(playnImage.getImage(), "isReady")) and playnImage.getImage().width() + playnImage.getImage().height() == 0:
            if java_predicate(timeDelayHelper, "isTime"):
                raise Exception("waitFor: Timeout Waiting or GameHtmlHasLoadedResourcesProcessor does not have this Image: " + (name if name is not None else "null"))
    

    # throws Exception
    def waitForAll(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        self.allTimeDelayHelper.setStartTime()
        hashtable = GameFeatureImageCacheFactory.getInstance().getHashtable()
        objectArray = HashtableUtil.getInstance().getKeysAsArray(hashtable)
        size = len(objectArray)
        PreLogUtil.put("Total: " + unicode(size), self, "waitForAll")
        for index in range(0, size):
            self.waitForATime(hashtable.get(objectArray[index]), objectArray[index], self.allTimeDelayHelper)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.HashtableUtil import HashtableUtil
# from org.microemu.device.playn.PlaynImage import PlaynImage


def _ImageCompleteUtil_instance():
    return ImageCompleteUtil()

lazy_static(ImageCompleteUtil, "instance", _ImageCompleteUtil_instance)

