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
# package org.allbinary.media.image.comparison.motion

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.util.event.handler.BasicEventHandler import BasicEventHandler
from ab.org.allbinary.media.image.comparison.ImageComparisonResultsListener import ImageComparisonResultsListener


@java_inherited_overloads
class MotionRectanglesWorker(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicEventHandler, ImageComparisonResultsListener))
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("imageComparisonInfoVector", None)
        vars(self).setdefault("motionRectangleConstraintsInterface", None)
        vars(self).setdefault("index", 0)
        vars(self).setdefault("running", False)

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageComparisonInfoVector = BasicArrayListD()
        if "motionRectangleConstraintsInterface" not in vars(self): self.motionRectangleConstraintsInterface = None
        if "index" not in vars(self): self.index = 0
        if "running" not in vars(self): self.running = False
    

    def __init__(self, motionRectangleConstraintsInterface):
        MotionRectanglesWorker._java_defaults(self)
        super(MotionRectanglesWorker, self).__init__()
        MotionRectanglesWorker._init_fields(self)
        self.motionRectangleConstraintsInterface = motionRectangleConstraintsInterface
    

    def onImageComparisonResultsEvent(self, imageComparisonResultsEvent):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultsEvent import ImageComparisonResultsEvent
        self.imageComparisonInfoVector.add(imageComparisonResultsEvent)
        self.run()
    

    def onEvent(self, allBinaryEventObject):
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultsEvent import ImageComparisonResultsEvent
        self.onImageComparisonResultsEvent(allBinaryEventObject)
    

    def isRunning(self):
        with self._lock:
            return MotionRectanglesWorker.__dict__["_isRunning_unlocked"].__get__(self, MotionRectanglesWorker)()

    def _isRunning_unlocked(self):
        return self.running
    

    def setRunning(self, running):
        with self._lock:
            return MotionRectanglesWorker.__dict__["_setRunning_unlocked"].__get__(self, MotionRectanglesWorker)(running)

    def _setRunning_unlocked(self, running):
        self.running = running
    

    def run(self):
        from ab.org.allbinary.media.image.comparison.motion.AllMotionRectangles import AllMotionRectangles
        from ab.org.allbinary.media.image.comparison.motion.AllMotionRectanglesResultsCacheSingleton import AllMotionRectanglesResultsCacheSingleton
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesResultsFrameCacheable import MotionRectanglesResultsFrameCacheable
        from ab.org.allbinary.media.image.comparison.motion.ConsolidateMotionRectangles import ConsolidateMotionRectangles
        from ab.org.allbinary.media.image.comparison.motion.ConsolidatedMotionRectanglesResultsCacheSingleton import ConsolidatedMotionRectanglesResultsCacheSingleton
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesResultsFrameCacheable import MotionRectanglesResultsFrameCacheable
        from ab.org.allbinary.media.image.comparison.motion.ConstrainedMotionRectangles import ConstrainedMotionRectangles
        from ab.org.allbinary.media.image.comparison.motion.ConstrainedMotionRectanglesResultsCacheSingleton import ConstrainedMotionRectanglesResultsCacheSingleton
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesResultsFrameCacheable import MotionRectanglesResultsFrameCacheable
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesResultsEvent import MotionRectanglesResultsEvent
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        from ab.org.allbinary.media.image.comparison.ImageComparisonResultsEvent import ImageComparisonResultsEvent
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.RUN)
            self.setRunning(True)
            timeHelper = TimeDelayHelper(1000)
            timeHelper.setStartTimeTNT()
            imageComparisonResultsEvent = self.imageComparisonInfoVector.get(0)
            imageComparisonInfo = imageComparisonResultsEvent.getImageComparisonResult()
            self.logUtil.putF(unicode(imageComparisonInfo), self, self.commonStrings.RUN)
            allMotionRectangles = AllMotionRectangles(imageComparisonInfo)
            AllMotionRectanglesResultsCacheSingleton.getInstance().add(MotionRectanglesResultsFrameCacheable(allMotionRectangles, imageComparisonInfo.getFrameTwo()))
            consolidatedMotionRectangles = ConsolidateMotionRectangles(allMotionRectangles)
            ConsolidatedMotionRectanglesResultsCacheSingleton.getInstance().add(MotionRectanglesResultsFrameCacheable(consolidatedMotionRectangles, imageComparisonInfo.getFrameTwo()))
            constrainedMotionRectangles = ConstrainedMotionRectangles(self.motionRectangleConstraintsInterface, consolidatedMotionRectangles)
            constrainedMotionRectangles.applyMotionRectangleConstraints(consolidatedMotionRectangles)
            ConstrainedMotionRectanglesResultsCacheSingleton.getInstance().add(MotionRectanglesResultsFrameCacheable(constrainedMotionRectangles, imageComparisonInfo.getFrameTwo()))
            self.fireEvent(MotionRectanglesResultsEvent(self, imageComparisonInfo.getFrameTwo(), constrainedMotionRectangles))
            self.imageComparisonInfoVector.remove(imageComparisonResultsEvent)
            self.index += 1
            self.logUtil.putF(CommonLabels.getInstance().ELAPSED + timeHelper.getElapsedTNT(), self, self.commonStrings.RUN)
            self.setRunning(False)
            self.logUtil.putF(self.commonStrings.END, self, self.commonStrings.RUN)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.RUN, e)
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


