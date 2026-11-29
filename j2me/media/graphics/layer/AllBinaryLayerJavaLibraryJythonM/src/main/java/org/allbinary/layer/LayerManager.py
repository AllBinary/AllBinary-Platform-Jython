# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
import threading


class LayerManager(object):
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.thread.SynchObject import SynchObject
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.logic.ABSystemWrapper import ABSystemWrapper
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.systemWrapper = ABSystemWrapper.getInstance()
        self.tsUtil = TsUtil.getInstance()
        if "layerManagerLogging" not in vars(self): self.layerManagerLogging = None
        self.list_ = BasicArrayListD()
        self.anyType = SynchObject()
    

    def __init__(self, layerManagerLogging):
        LayerManager._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.layerManagerLogging = layerManagerLogging
    

    def contains(self, layerInterface):
        return self.list_.contains(layerInterface)
    

    # throws Exception
    def update(self, layerInterface):
        had = self.list_.remove(layerInterface)
        if had:
            nextLayerInterface = None
            size = self.list_.size()
            for index in range(0, size):
                nextLayerInterface = self.list_.get(index)
                if layerInterface.getZP() > nextLayerInterface.getZP():
                    self.list_.addAt(index, layerInterface)
                    return
            self.list_.add(layerInterface)
    

    # throws Exception
    def insert(self, layerInterface):
        nextLayerInterface = None
        size = self.list_.size()
        for index in range(0, size):
            nextLayerInterface = self.list_.get(index)
            if layerInterface.getZP() > nextLayerInterface.getZP():
                self.appendAt(layerInterface, index)
                return
        self.append(layerInterface)
    

    # throws Exception
    def append(self, layerInterface):
        self.layerManagerLogging.append(layerInterface)
        self.list_.add(layerInterface)
    

    # throws Exception
    def appendAt(self, layerInterface, index):
        self.layerManagerLogging.appendAt(layerInterface, index)
        self.list_.addAt(index, layerInterface)
    

    # throws Exception
    def remove(self, layerInterface):
        with java_monitor(self.anyType):
            self.layerManagerLogging.remove(layerInterface)
            result = self.list_.remove(layerInterface)
            self.layerManagerLogging.removeResult(self, layerInterface, result)
    

    def getLayerAt(self, index):
        return self.list_.objectArray[index]
    

    def getSize(self):
        return self.list_.size()
    

    # throws Exception
    def cleanup(self):
        with java_monitor(self.anyType):
            self.list_.clear()
            self.layerManagerLogging.clear()
            self.tsUtil.gc()
            self.tsUtil.gc()
    

    def paint(self, g, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        with java_monitor(self.anyType):
            comp = None
            index = self.list_.size()
            while True:
                index = index - 1
                if not (index >= 0): break
                comp = self.list_.objectArray[index]
                if comp is not None and java_predicate(comp, "isVisible"):
                    comp.paint(g)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.ABSystemWrapper import ABSystemWrapper


