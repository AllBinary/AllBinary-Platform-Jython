# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.image.ImageCompleteUtil import ImageCompleteUtil


@java_inherited_overloads
class ImageWaitCompleteUtil(ImageCompleteUtil):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("allTimeDelayHelper", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.logUtil = LogUtil.getInstance()
        self.timeDelayHelper = TimeDelayHelper(18000)
        self.allTimeDelayHelper = TimeDelayHelper(120000)
    

    def __init__(self):
        ImageWaitCompleteUtil._java_defaults(self)
        super(ImageWaitCompleteUtil, self).__init__()
        ImageWaitCompleteUtil._init_fields(self)
    

    # throws Exception
    @java_hints(image="Image", name="str")
    def waitForImage(self, image, name):
        from ab.javax.microedition.lcdui.Image import Image
        self.timeDelayHelper.setStartTimeTNT()
        self.waitForATime(image, name, self.timeDelayHelper)
    

    # throws Exception
    @java_hints(name="str")
    def handleTimeout(self, name):
        if java_predicate(self.timeDelayHelper, "isTimeTNT"):
            raise Exception("isReady: Timeout Waiting or GameHtmlHasLoadedResourcesProcessor does not have this Image: " + (name if name is not None else "null"))
    

    # throws Exception
    @java_hints(image="Image", name="str", timeDelayHelper="TimeDelayHelper")
    def waitForATime(self, image, name, timeDelayHelper):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        from ab.org.microemu.device.playn.PlaynImage import PlaynImage
        from ab.playn.core.CoreImage import CoreImage
        playnImage = image
        playnCoreImage = playnImage.getImage()
        while not (java_predicate(playnCoreImage, "isReady")) or playnCoreImage.width() + playnCoreImage.height() <= 0:
            if java_predicate(timeDelayHelper, "isTimeTNT"):
                raise Exception("waitFor: Timeout Waiting or GameHtmlHasLoadedResourcesProcessor does not have this Image: " + (name if name is not None else "null"))
        if not (java_predicate(image, "isReady")):
            image.init(image.getImage())
    

    # throws Exception
    def waitForAll(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        self.allTimeDelayHelper.setStartTimeTNT()
        hashtable = GameFeatureImageCacheFactory.getInstance().getHashtableP()
        objectArray = HashtableUtil.getInstance().getKeysAsArray(hashtable)
        size = len(objectArray)
        PreLogUtil.put("Image Total: " + unicode(size), self, "waitForAll")
        for index in range(0, size):
            self.waitForATime(hashtable.get(objectArray[index]), objectArray[index], self.allTimeDelayHelper)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.HashtableUtil import HashtableUtil
# from org.microemu.device.playn.PlaynImage import PlaynImage
# from playn.core.CoreImage import CoreImage


