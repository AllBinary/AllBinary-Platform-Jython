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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.canvas.Processor import Processor
from ab.org.allbinary.image.ImageCacheBase import ImageCacheBase


@java_inherited_overloads
class ImageCache(ImageCacheBase):
    NULL_IMAGE_CACHE = None
    _lock = threading.RLock()
    @java_inherited_overloads
    class NotHTMLProcessor(Processor):

        def __init__(self):
            super(ImageCache.NotHTMLProcessor, self).__init__()
        

        def process(self):
            self._java_outer.concurrentImageLoadingProcessor.runTask()
    @java_inherited_overloads
    class NotHTMLEndProcessor(Processor):

        def __init__(self):
            super(ImageCache.NotHTMLEndProcessor, self).__init__()
        

        def process(self):
            from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
            from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
            progressCanvas = ProgressCanvasFactory.getInstance()
            progressCanvas.endIfPaintedSinceStart()
    @java_inherited_overloads
    class HTMLEndProcessor(Processor):

        def __init__(self):
            super(ImageCache.HTMLEndProcessor, self).__init__()
        

        def process(self):
            from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
            from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
            size = self._java_outer.gdResources.currentLayoutRequiredTotal
            if size == 0:
                progressCanvas = ProgressCanvasFactory.getInstance()
                progressCanvas.endIfPaintedSinceStart()
            elif self._java_outer.totalLoaded > java_idiv(size, 12):
                progressCanvas = ProgressCanvasFactory.getInstance()
                progressCanvas.endIfPaintedSinceStart()
                self._java_outer.endProcessor = java_new_inner(self._java_outer, ImageCache.NotHTMLEndProcessor)
    @java_inherited_overloads
    class FirstProcessor(Processor):

        def __init__(self):
            super(ImageCache.FirstProcessor, self).__init__()
        

        def process(self):
            self._java_outer.firstProcess()
    def _java_defaults(self):
        vars(self).setdefault("tsUtil", None)
        vars(self).setdefault("concurrentImageLoadingProcessor", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("resourceUtil", None)
        vars(self).setdefault("gameGlobalsFactory", None)
        vars(self).setdefault("gdResources", None)
        vars(self).setdefault("loadNowList", None)
        vars(self).setdefault("loadSoonList", None)
        vars(self).setdefault("loadList", None)
        vars(self).setdefault("loadAfterList", None)
        vars(self).setdefault("lock", None)
        vars(self).setdefault("firstTime", False)
        vars(self).setdefault("totalLoaded", 0)
        vars(self).setdefault("progressEnded_field", False)
        vars(self).setdefault("hasAnyLazyAnimationFactories", False)
        vars(self).setdefault("processor", None)
        vars(self).setdefault("endProcessor", None)
        vars(self).setdefault("LOAD_IMAGE_FOR_ANIMATION", None)

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.canvas.GameGlobalsFactory import GameGlobalsFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.game.gd.resource.GDResources import GDResources
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.thread.ConcurrentImageLoadingProcessor import ConcurrentImageLoadingProcessor
        from ab.org.allbinary.thread.SynchObject import SynchObject
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.tsUtil = TsUtil.getInstance()
        self.concurrentImageLoadingProcessor = ConcurrentImageLoadingProcessor(self)
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.resourceUtil = ResourceUtil.getInstance()
        self.gameGlobalsFactory = GameGlobalsFactory.getInstance()
        self.gdResources = GDResources.getInstance()
        self.loadNowList = BasicArrayListD()
        self.loadSoonList = BasicArrayListD()
        self.loadList = BasicArrayListD()
        self.loadAfterList = BasicArrayListD()
        self.lock = SynchObject()
        self.firstTime = True
        self.totalLoaded = 0
        self.progressEnded_field = False
        self.hasAnyLazyAnimationFactories = False
        self.processor = java_new_inner(self, ImageCache.FirstProcessor)
        self.endProcessor = Processor.getInstance()
        self.LOAD_IMAGE_FOR_ANIMATION = "Load Image Animation"
    

    def __init__(self):
        ImageCache._java_defaults(self)
        super(ImageCache, self).__init__()
        ImageCache._init_fields(self)
    

    def firstProcess(self):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        logUtil = LogUtil.getInstance()
        isHTML = java_predicate(J2MEUtil, "isHTML")
        if isHTML:
            self.processor = Processor.getInstance()
            self.endProcessor = java_new_inner(self, ImageCache.HTMLEndProcessor)
        else:
            self.processor = java_new_inner(self, ImageCache.NotHTMLProcessor)
            self.endProcessor = java_new_inner(self, ImageCache.NotHTMLEndProcessor)
            try:
                self.runTask()
            except Exception as e:
                logUtil.putF(self.commonStrings.EXCEPTION, self, self.commonStrings.END_METHOD_NAME)
    

    @java_hints(renderer="object")
    def addListener(self, renderer):
        pass
    

    # throws Exception
    def waitForLoadNow(self):
        from ab.org.allbinary.game.canvas.ABToGBUtil import ABToGBUtil
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        if self.firstTime:
            abToGBUtil = ABToGBUtil.getInstance()
            abCanvas = abToGBUtil.abCanvas
            while java_predicate(self.loadNowList, "isEmpty") and (not (java_predicate(abCanvas, "isInitialized")) or (java_predicate(abCanvas, "isInitialized") and self.hasAnyLazyAnimationFactories)) and not (self.progressEnded_field):
                time.sleep((120) / 1000)
            self.firstTime = False
    

    # throws Exception
    def loadImageForAnimation(self):
        from ab.org.allbinary.J2MEUtil import J2MEUtil
        from ab.org.allbinary.animation.image.LazyImageRotationAnimation import LazyImageRotationAnimation
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        lazyImageRotationAnimation = None
        with java_monitor(self.lock):
            if java_predicate(self.loadNowList, "isEmpty"):
                self.endProcessor.process()
                if java_predicate(self.loadSoonList, "isEmpty"):
                    if java_predicate(self.loadAfterList, "isEmpty"):
                        if self.firstTime:
                            pass
                        elif self.gameGlobalsFactory.newCanvas:
                            pass
                        else:
                            self.loadNextImage()
                        return
                    else:
                        lazyImageRotationAnimation = self.loadAfterList.get(0)
                        if self.loadImageForLazyAnimation(lazyImageRotationAnimation):
                            self.loadAfterList.remove(lazyImageRotationAnimation)
                else:
                    lazyImageRotationAnimation = self.loadSoonList.get(0)
                    if self.loadImageForLazyAnimation(lazyImageRotationAnimation):
                        self.loadSoonList.remove(lazyImageRotationAnimation)
                return
            lazyImageRotationAnimation = self.loadNowList.get(0)
        if self.loadImageForLazyAnimation(lazyImageRotationAnimation):
            with java_monitor(self.lock):
                self.loadNowList.remove(lazyImageRotationAnimation)
            if lazyImageRotationAnimation.layoutIndex != 0:
                list_ = self.getAssociated(lazyImageRotationAnimation)
                with java_monitor(self.lock):
                    size = list_.size()
                    if size > 0:
                        self.loadSoonList.addAllList(list_)
            progressCanvas = ProgressCanvasFactory.getInstance()
            isHTML = java_predicate(J2MEUtil, "isHTML")
            if java_predicate(self.loadNowList, "isEmpty") and (not (isHTML) or self.firstTime):
                progressCanvas.endFromInitialLazyLoadingComplete()
            else:
                if java_irem(self.totalLoaded, 10) == 0:
                    progressCanvas.addNormalPortion(1, self.LOAD_IMAGE_FOR_ANIMATION)
    

    # throws Exception
    def loadImages(self):
        while not (java_predicate(self.loadList, "isEmpty")) or not (java_predicate(self.loadNowList, "isEmpty")):
            self.loadImageForAnimations()
            self.loadNextImage()
    

    # throws Exception
    def loadImageForAnimations(self):
        while not (java_predicate(self.loadNowList, "isEmpty")):
            self.loadImageForAnimation()
    

    # throws Exception
    def loadRemainingAnimations(self):
        from ab.org.allbinary.animation.image.LazyImageRotationAnimation import LazyImageRotationAnimation
        while not (java_predicate(self.loadAfterList, "isEmpty")) or not (java_predicate(self.loadNowList, "isEmpty")):
            while not (java_predicate(self.loadNowList, "isEmpty")):
                self.loadImageForAnimation()
            lazyImageRotationAnimation = None
            with java_monitor(self.lock):
                if not (java_predicate(self.loadAfterList, "isEmpty")):
                    lazyImageRotationAnimation = self.loadAfterList.removeAt(0)
            if lazyImageRotationAnimation is not None:
                self.loadImageForLazyAnimation(lazyImageRotationAnimation)
    

    # throws Exception
    @java_hints(lazyImageRotationAnimation="LazyImageRotationAnimation")
    def loadImageForLazyAnimation(self, lazyImageRotationAnimation):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.image.LazyImageRotationAnimation import LazyImageRotationAnimation
        image = lazyImageRotationAnimation.animationInterfaceFactoryInterface.getImage()
        if self.loadImage(image):
            lazyImageRotationAnimation.setRealAnimation()
            return True
        return False
    

    # throws Exception
    def loadNextImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        image = None
        with java_monitor(self.lock):
            if self.loadList.size() == 0:
                return
            image = self.loadList.removeAt(0)
        self.loadImage(image)
    

    # throws Exception
    @java_hints(image="Image")
    def loadImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        if java_predicate(image, "isReady"):
            return True
        else:
            if image.getImage() is not None:
                if image.setReady():
                    if java_predicate(image, "isReady"):
                        self.totalLoaded = self.totalLoaded + 1 if self.totalLoaded != 2147483647 else -2147483648
                        return True
            else:
                key = image.getName()
                image2 = self.creatImage(key)
                if java_predicate(image2, "isReady"):
                    self.init(image, image2)
                    return True
                else:
                    image.setImage(image2.getImage())
        return False
    

    # throws Exception
    @java_hints(image="Image", image2="Image")
    def init(self, image, image2):
        from ab.javax.microedition.lcdui.Image import Image
        image.init(image2.getImage())
    

    # throws Exception
    @java_hints(key="str")
    def creatImage(self, key):
        from ab.org.allbinary.image.ImageFactory import ImageFactory
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        inputStream = self.resourceUtil.getResourceAsStream(key)
        image = ImageFactory.getInstance().createImageFromInputStream(inputStream)
        image.setName(key)
        return image
    

    # throws Exception
    @java_hints(caller="str", width="int", height="int")
    def get(self, caller, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        foundIndex = self.getIndexWH(width, height)
        image = self.getFromAvailable(foundIndex, width, height)
        if image is NullImage.NULL_IMAGE:
            self.volume = (_jw if [_jw for _jw in (self.volume + width * height,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if self.volume > 32000:
                self.tsUtil.gc()
                self.volume = 0
            image = self.createImage(caller, width, height)
            if self.nextIndex > (_jw if [_jw for _jw in (len(self.widths) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
                if foundIndex == -1:
                    foundIndex = self.nextIndex
                    self.widths[self.nextIndex] = width
                    self.heights[self.nextIndex] = height
                    self.nextIndex = self.nextIndex + 1 if self.nextIndex != 2147483647 else -2147483648
                self.listOfList[foundIndex].add(image)
        return image
    

    # throws Exception
    @java_hints(key="object")
    def getWithKey(self, key):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.system.Memory import Memory
        image = self.getImage(key)
        if image is NullImage.NULL_IMAGE:
            inputStream = None
            try:
                image = self.createImageFromInputStream(key, inputStream)
            except Exception as e:
                self.logUtil.put("Exception: Trying Again After GC", self, self.commonStrings.GET, e)
                self.logUtil.putF(unicode(StringMaker().append("InputStream: ").append(StringUtil.getInstance().toString(inputStream))), self, self.commonStrings.GET)
                self.tsUtil.gc()
                self.tsUtil.gc()
                self.logUtil.putF(Memory.getInfo(), self, self.commonStrings.GET)
                time.sleep((100) / 1000)
                image = self.createImageFromInputStream(key, inputStream)
            self.hashtable.put(key, image)
        return image
    

    @java_hints(key="object")
    def getIndex(self, key):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.game.gd.resource.GDResources import GDResources
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        gdResources = GDResources.getInstance()
        resourceStringArray = gdResources.resourceStringArray
        size = len(resourceStringArray)
        for index in range(0, size):
            if resourceStringArray[index] == key:
                return index
        self.logUtil.putF(unicode(StringMaker().append("unable to find key: ").append(StringUtil.getInstance().toString(key))), self, self.commonStrings.RUN)
        raise RuntimeError()
    

    # throws Exception
    @java_hints(key="object", inputStream="InputStream")
    def createImageFromInputStream(self, key, inputStream):
        from ab.java.io.InputStream import InputStream
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.game.gd.resource.GDLazyResources import GDLazyResources
        gdLazyResources = GDLazyResources.getInstance()
        resourceStringArray = gdLazyResources.requiredResourcesBeforeLoadingArray
        size = len(resourceStringArray)
        for index in range(0, size):
            if key == resourceStringArray[index]:
                return self.creatImage(key)
        self.runTask()
        index = self.getIndex(key)
        width = gdLazyResources.imageResourceWidthArray[index]
        height = gdLazyResources.imageResourceHeightArray[index]
        image = self.createImageLater(key, width, height)
        with java_monitor(self.lock):
            self.loadList.add(image)
        return image
    

    # throws Exception
    @java_hints(key="str", width="int", height="int")
    def createImageLater(self, key, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        return Image.createImageLater(key, width, height)
    

    @java_hints(lazyImageRotationAnimation="LazyImageRotationAnimation")
    def getAssociated(self, lazyImageRotationAnimation):
        from ab.org.allbinary.animation.image.LazyImageRotationAnimation import LazyImageRotationAnimation
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = BasicArrayListD()
        with java_monitor(self.lock):
            lazyImageRotationAnimation2 = None
            size = self.loadAfterList.size()
            for index in range(0, size):
                lazyImageRotationAnimation2 = self.loadAfterList.get(index)
                if lazyImageRotationAnimation2.instanceId == lazyImageRotationAnimation.instanceId:
                    list_.add(lazyImageRotationAnimation2)
            size2 = list_.size()
            for index in range(0, size2):
                self.loadAfterList.remove(list_.get(index))
        return list_
    

    @java_hints(lazyImageRotationAnimation="LazyImageRotationAnimation")
    def add(self, lazyImageRotationAnimation):
        from ab.org.allbinary.animation.image.LazyImageRotationAnimation import LazyImageRotationAnimation
        with java_monitor(self.lock):
            self.loadAfterList.add(lazyImageRotationAnimation)
    

    # throws Exception
    @java_hints(lazyImageRotationAnimation="LazyImageRotationAnimation")
    def insertFirst(self, lazyImageRotationAnimation):
        from ab.org.allbinary.animation.image.LazyImageRotationAnimation import LazyImageRotationAnimation
        if self.loadNowList.contains(lazyImageRotationAnimation):
            pass
        else:
            with java_monitor(self.lock):
                self.loadNowList.add(lazyImageRotationAnimation)
                self.loadAfterList.remove(lazyImageRotationAnimation)
        self.runTask()
    

    def progressEnded(self):
        self.progressEnded_field = True
    

    # throws Exception
    def runTask(self):
        self.processor.process()
    

    def initProgress(self):
        if self.firstTime:
            self.firstTime = False
    

    def isLazy(self):
        return True
# from java.io.InputStream import InputStream
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.J2MEUtil import J2MEUtil
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.animation.image.LazyImageRotationAnimation import LazyImageRotationAnimation
# from org.allbinary.canvas.GameGlobalsFactory import GameGlobalsFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.game.canvas.ABToGBUtil import ABToGBUtil
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.game.gd.resource.GDLazyResources import GDLazyResources
# from org.allbinary.game.gd.resource.GDResources import GDResources
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.system.Memory import Memory
# from org.allbinary.thread.BaseImageLoadingProcessor import BaseImageLoadingProcessor
# from org.allbinary.thread.ConcurrentImageLoadingProcessor import ConcurrentImageLoadingProcessor
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper


def _ImageCache_NULL_IMAGE_CACHE():
    return ImageCache()

lazy_static(ImageCache, "NULL_IMAGE_CACHE", _ImageCache_NULL_IMAGE_CACHE)

