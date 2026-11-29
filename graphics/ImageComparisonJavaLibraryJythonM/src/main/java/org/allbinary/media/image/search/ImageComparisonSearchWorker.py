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
# package org.allbinary.media.image.search

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler
from ab.org.allbinary.media.image.comparison.ImageComparisonResultsListener import ImageComparisonResultsListener


@java_inherited_overloads
class ImageComparisonSearchWorker(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicEventHandler, ImageComparisonResultsListener))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("imageComparisonInfoVector", None)
        vars(self).setdefault("index", 0)
        vars(self).setdefault("running", False)
        vars(self).setdefault("imageSearchConstraintsInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "imageComparisonInfoVector" not in vars(self): self.imageComparisonInfoVector = None
        if "index" not in vars(self): self.index = 0
        if "running" not in vars(self): self.running = False
        if "imageSearchConstraintsInterface" not in vars(self): self.imageSearchConstraintsInterface = None
    

    def __init__(self, imageSearchConstraintsInterface):
        ImageComparisonSearchWorker._java_defaults(self)
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        super(ImageComparisonSearchWorker, self).__init__()
        ImageComparisonSearchWorker._init_fields(self)
        self.imageComparisonInfoVector = BasicArrayListD()
        self.imageSearchConstraintsInterface = imageSearchConstraintsInterface
    

    def onImageComparisonResultsEvent(self, imageComparisonResultsEvent):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultsEvent import ImageComparisonResultsEvent
        self.imageComparisonInfoVector.add(imageComparisonResultsEvent.getImageComparisonResult())
        self.run()
    

    def onEvent(self, allBinaryEventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultsEvent import ImageComparisonResultsEvent
        self.onImageComparisonResultsEvent(allBinaryEventObject)
    

    def isRunning(self):
        with self._lock:
            return ImageComparisonSearchWorker.__dict__["_isRunning_unlocked"].__get__(self, ImageComparisonSearchWorker)()

    def _isRunning_unlocked(self):
        return self.running
    

    def setRunning(self, running):
        with self._lock:
            return ImageComparisonSearchWorker.__dict__["_setRunning_unlocked"].__get__(self, ImageComparisonSearchWorker)(running)

    def _setRunning_unlocked(self, running):
        self.running = running
    

    def run(self):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.RUN)
            self.setRunning(True)
            timeHelper = TimeDelayHelper(1000)
            timeHelper.setStartTimeTNT()
            imageComparisonInfo = self.imageComparisonInfoVector.get(0)
            self.logUtil.putF(unicode(imageComparisonInfo), self, self.commonStrings.RUN)
            latestBufferedImage = imageComparisonInfo.getBufferedImages()[1]
            self.imageComparisonInfoVector.remove(imageComparisonInfo)
            self.index += 1
            self.logUtil.putF(CommonLabels.getInstance().ELAPSED + timeHelper.getElapsedTNT(), self, self.commonStrings.RUN)
            self.setRunning(False)
            self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
# from org.allbinary.media.image.comparison.ImageComparisonResultsEvent import ImageComparisonResultsEvent
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


