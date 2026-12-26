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
# package org.allbinary.thread

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.thread.BaseImageLoadingProcessor import BaseImageLoadingProcessor
from ab.org.allbinary.thread.ABRunnable import ABRunnable


@java_inherited_overloads
class ConcurrentImageLoadingProcessor(BaseImageLoadingProcessor):
    @java_inherited_overloads
    class ImageCacheRunnable(ABRunnable):
        def _java_defaults(self):
            vars(self).setdefault("imageCache", None)

        def _init_fields(self):
            if "imageCache" not in vars(self): self.imageCache = None
        

        @java_hints(imageCache="ImageCache")
        def __init__(self, imageCache):
            ConcurrentImageLoadingProcessor.ImageCacheRunnable._java_defaults(self)
            from ab.org.allbinary.image.ImageCache import ImageCache
            super(ConcurrentImageLoadingProcessor.ImageCacheRunnable, self).__init__()
            ConcurrentImageLoadingProcessor.ImageCacheRunnable._init_fields(self)
            self.imageCache = imageCache
        

        def run(self):
            from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
            from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
            from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
            from ab.org.allbinary.string.CommonStrings import CommonStrings
            logUtil = LogUtil.getInstance()
            try:
                self.setRunning(True)
                self.imageCache.waitForLoadNow()
                self.imageCache.loadImages()
                self.imageCache.loadRemainingAnimations()
                self.setRunning(False)
                progressCanvas = ProgressCanvasFactory.getInstance()
                if not (progressCanvas.inProgress):
                    progressCanvas.endFromInitialLazyLoadingComplete()
            except Exception as e:
                self.setRunning(False)
                commonStrings = CommonStrings.getInstance()
                logUtil.put(commonStrings.EXCEPTION, self, commonStrings.RUN, e)
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("runnable", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "runnable" not in vars(self): self.runnable = None
    

    @java_hints(imageCache="ImageCache")
    def __init__(self, imageCache):
        ConcurrentImageLoadingProcessor._java_defaults(self)
        from ab.org.allbinary.image.ImageCache import ImageCache
        super(ConcurrentImageLoadingProcessor, self).__init__()
        ConcurrentImageLoadingProcessor._init_fields(self)
        self.runnable = java_new_inner(self, ConcurrentImageLoadingProcessor.ImageCacheRunnable, imageCache)
    

    def runTask(self):
        from ab.org.allbinary.thread.ImageThreadPool import ImageThreadPool
        if not (java_predicate(self.runnable, "isRunning")):
            ImageThreadPool.getInstance().runTask(self.runnable)
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


