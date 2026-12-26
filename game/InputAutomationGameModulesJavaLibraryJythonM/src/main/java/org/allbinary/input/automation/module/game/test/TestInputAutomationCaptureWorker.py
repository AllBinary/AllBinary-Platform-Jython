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
# package org.allbinary.input.automation.module.game.test

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.automation.module.AbstractInputAutomationWorker import AbstractInputAutomationWorker


@java_inherited_overloads
class TestInputAutomationCaptureWorker(AbstractInputAutomationWorker):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("genericProfileActions", None)
        vars(self).setdefault("MESSAGE", None)
        vars(self).setdefault("PROCESS_DATA_WORKER_RESULTS", None)
        vars(self).setdefault("IMAGE_AVAILABLE_SO_PROCESSING", None)
        vars(self).setdefault("IMAGE_NOT_AVAILABLE", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "genericProfileActions" not in vars(self): self.genericProfileActions = None
        self.MESSAGE = "GenericInputAutomationCaptureWorker"
        self.PROCESS_DATA_WORKER_RESULTS = "processDataWorkerResults"
        self.IMAGE_AVAILABLE_SO_PROCESSING = "Image Available so processing"
        self.IMAGE_NOT_AVAILABLE = "Image Not Available"
    

    @java_hints(inputAutomationActionInterface="InputAutomationActionInterface", genericProfileActions="GenericProfileActions", imageComparatorConstraintsInterface="ImageComparatorConstraintsInterface", motionRectangleConstraintsInterface="MotionRectangleConstraintsInterface")
    def __init__(self, inputAutomationActionInterface, genericProfileActions, imageComparatorConstraintsInterface, motionRectangleConstraintsInterface):
        TestInputAutomationCaptureWorker._java_defaults(self)
        from ab.org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
        from ab.org.allbinary.media.image.comparison.ImageComparatorConstraintsInterface import ImageComparatorConstraintsInterface
        from ab.org.allbinary.media.image.comparison.motion.MotionRectangleConstraintsInterface import MotionRectangleConstraintsInterface
        super(TestInputAutomationCaptureWorker, self).__init__(inputAutomationActionInterface)
        TestInputAutomationCaptureWorker._init_fields(self)
        self.logUtil.putF(self.MESSAGE, self, self.commonStrings.CONSTRUCTOR)
        self.setGenericProfileActions(genericProfileActions)
    

    # throws Exception
    def processDataWorkerResults(self):
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileAction import GenericProfileAction
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
        from ab.org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
        from ab.org.allbinary.logic.util.cache.J2SECacheInterface import J2SECacheInterface
        cacheInterface = CapturedBufferedImagesCacheSingleton.getInstance()
        if cacheInterface.keySet().size() > 0:
            self.logUtil.putF(self.IMAGE_AVAILABLE_SO_PROCESSING, self, self.PROCESS_DATA_WORKER_RESULTS)
            anyType = cacheInterface.keySet().toArray()[0]
            hashMap = self.getGenericProfileActions().getHashMap()
            set = hashMap.keySet()
            actionNameArray = set.toArray()
            size = len(actionNameArray)
            for index in range(0, size):
                actionNameString = actionNameArray[index]
                genericProfileAction = hashMap.get(actionNameString)
                genericProfileActionScript = genericProfileAction.getGenericProfileActionScript()
                vector = genericProfileActionScript.getProfileActionConditionInterfaceVector()
            cacheInterface.get(anyType)
        else:
            self.logUtil.putF(self.IMAGE_NOT_AVAILABLE, self, self.PROCESS_DATA_WORKER_RESULTS)
    

    # throws Exception
    def process(self):
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.PROCESS)
        self.startDataWorkers()
        self.processDataWorkerResults()
    

    def getGenericProfileActions(self):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
        return self.genericProfileActions
    

    @java_hints(genericProfileActions="GenericProfileActions")
    def setGenericProfileActions(self, genericProfileActions):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
        self.genericProfileActions = genericProfileActions
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileAction import GenericProfileAction
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileActions import GenericProfileActions
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
# from org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.cache.J2SECacheInterface import J2SECacheInterface
# from org.allbinary.media.image.comparison.ImageComparatorConstraintsInterface import ImageComparatorConstraintsInterface
# from org.allbinary.media.image.comparison.motion.MotionRectangleConstraintsInterface import MotionRectangleConstraintsInterface


