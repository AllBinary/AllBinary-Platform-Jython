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
# package org.allbinary.input.automation.module.generic

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.input.automation.module.AbstractInputAutomationWorker import AbstractInputAutomationWorker


@java_inherited_overloads
class GenericInputAutomationWorker(AbstractInputAutomationWorker):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("PROCESS_DATA_WORKER_RESULTS", None)
        vars(self).setdefault("lastFrame", None)
        vars(self).setdefault("frame", None)
        vars(self).setdefault("genericProfile", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.PROCESS_DATA_WORKER_RESULTS = "processDataWorkerResults"
        self.lastFrame = int(-1)
        if "frame" not in vars(self): self.frame = None
        if "genericProfile" not in vars(self): self.genericProfile = None
    

    @java_hints(inputAutomationActionInterface="InputAutomationActionInterface", genericProfile="GenericProfile", motionRectangleConstraintsInterface="MotionRectangleConstraintsInterface", imageComparatorConstraintsInterface="ImageComparatorConstraintsInterface")
    def __init__(self, inputAutomationActionInterface, genericProfile, motionRectangleConstraintsInterface, imageComparatorConstraintsInterface):
        GenericInputAutomationWorker._java_defaults(self)
        from ab.org.allbinary.input.automation.module.generic.GenericProfileCaptureWorkerFactory import GenericProfileCaptureWorkerFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerType import GenericProfileDataWorkerType
        from ab.org.allbinary.media.image.comparison.ImageComparatorConstraintsInterface import ImageComparatorConstraintsInterface
        from ab.org.allbinary.media.image.comparison.ImageComparisonWorker import ImageComparisonWorker
        from ab.org.allbinary.media.image.comparison.motion.MotionRectangleConstraintsInterface import MotionRectangleConstraintsInterface
        from ab.org.allbinary.media.image.comparison.motion.MotionRectanglesWorker import MotionRectanglesWorker
        super(GenericInputAutomationWorker, self).__init__(inputAutomationActionInterface)
        GenericInputAutomationWorker._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.setCaptureWorker(GenericProfileCaptureWorkerFactory.getInstance(genericProfile))
        self.setInputAutomationActionInterface(inputAutomationActionInterface)
        self.setImageComparisonWorker(ImageComparisonWorker(imageComparatorConstraintsInterface))
        self.setMotionRectanglesWorker(MotionRectanglesWorker(motionRectangleConstraintsInterface))
        self.setGenericProfile(genericProfile)
        vector = self.getGenericProfile().getGenericProfileDataWorkerTypeVector()
        size = vector.size()
        for index in range(0, size):
            genericProfileDataWorkerType = vector.get(index)
            self.logUtil.putF("Adding Listener: " + java_str(genericProfileDataWorkerType), self, self.commonStrings.CONSTRUCTOR)
            if genericProfileDataWorkerType is GenericProfileDataWorkerType.COMPARISON:
                self.getCaptureWorker().addListenerInterface(self.getImageComparisonWorker())
            elif genericProfileDataWorkerType is GenericProfileDataWorkerType.MOTION:
                self.getImageComparisonWorker().addListenerInterface(self.getMotionRectanglesWorker())
    

    # throws Exception
    def processDataWorkerResults(self):
        from ab.org.allbinary.input.automation.module.generic.CaptureWorkerUtil import CaptureWorkerUtil
        from ab.java.util.HashMap import HashMap
        from ab.java.util.Set import Set
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileAction import GenericProfileAction
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
        from ab.org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
        from ab.org.allbinary.logic.util.cache.J2SECacheInterface import J2SECacheInterface
        self.logUtil.putF(self.commonStrings.START, self, self.PROCESS_DATA_WORKER_RESULTS)
        self.waitForDataWorkers()
        cacheInterface = CapturedBufferedImagesCacheSingleton.getInstance()
        keyArray = cacheInterface.keySet().toArray()
        if len(keyArray) > 0:
            self.logUtil.putF("Image Available", self, self.PROCESS_DATA_WORKER_RESULTS)
            self.setFrame(keyArray[len(keyArray) - 1])
            if self.getFrame() > self.lastFrame:
                self.logUtil.putF("Processing new frame: " + java_str(self.getFrame()), self, self.PROCESS_DATA_WORKER_RESULTS)
                hashMap = self.getGenericProfile().getGenericProfileActions().getHashMap()
                set = hashMap.keySet()
                self.logUtil.putF("Processing " + unicode(set.size()) + "Actions", self, self.PROCESS_DATA_WORKER_RESULTS)
                actionNameArray = set.toArray()
                size = len(actionNameArray)
                for index in range(0, size):
                    actionNameString = actionNameArray[index]
                    self.logUtil.putF("Processing Action: " + (actionNameString if actionNameString is not None else "null"), self, self.PROCESS_DATA_WORKER_RESULTS)
                    genericProfileAction = hashMap.get(actionNameString)
                    genericProfileActionScript = genericProfileAction.getGenericProfileActionScript()
                    vector = genericProfileActionScript.getProfileActionConditionInterfaceVector()
                    CaptureWorkerUtil.processProfileActionConditions(vector, self.getFrame())
                self.lastFrame = self.getFrame()
        else:
            self.logUtil.putF("Image Not Available", self, self.PROCESS_DATA_WORKER_RESULTS)
    

    # throws Exception
    def process(self):
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.PROCESS)
        self.startDataWorkers()
        self.processDataWorkerResults()
    

    def getGenericProfile(self):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
        return self.genericProfile
    

    @java_hints(genericProfile="GenericProfile")
    def setGenericProfile(self, genericProfile):
        from ab.org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
        self.genericProfile = genericProfile
    

    def getFrame(self):
        return self.frame
    

    @java_hints(frame="int")
    def setFrame(self, frame):
        self.frame = frame
# from java.util.HashMap import HashMap
# from java.util.Set import Set
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.input.automation.module.InputAutomationActionInterface import InputAutomationActionInterface
# from org.allbinary.input.automation.module.generic.configuration.profile.GenericProfile import GenericProfile
# from org.allbinary.input.automation.module.generic.configuration.profile.GenericProfileDataWorkerType import GenericProfileDataWorkerType
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.GenericProfileAction import GenericProfileAction
# from org.allbinary.input.automation.module.generic.configuration.profile.actions.script.GenericProfileActionScript import GenericProfileActionScript
# from org.allbinary.input.media.image.capture.CapturedBufferedImagesCacheSingleton import CapturedBufferedImagesCacheSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.util.cache.J2SECacheInterface import J2SECacheInterface
# from org.allbinary.media.image.comparison.ImageComparatorConstraintsInterface import ImageComparatorConstraintsInterface
# from org.allbinary.media.image.comparison.ImageComparisonWorker import ImageComparisonWorker
# from org.allbinary.media.image.comparison.motion.MotionRectangleConstraintsInterface import MotionRectangleConstraintsInterface
# from org.allbinary.media.image.comparison.motion.MotionRectanglesWorker import MotionRectanglesWorker


