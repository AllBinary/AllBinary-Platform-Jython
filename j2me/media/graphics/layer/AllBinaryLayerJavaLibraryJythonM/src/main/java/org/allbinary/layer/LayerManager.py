# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    

    @java_hints(layerManagerLogging="LayerManagerLoggingBase")
    def __init__(self, layerManagerLogging):
        LayerManager._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.layerManagerLogging = layerManagerLogging
    

    @java_hints(layerInterface="AllBinaryLayer")
    def contains(self, layerInterface):
        return self.list_.contains(layerInterface)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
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
    @java_hints(layerInterface="AllBinaryLayer")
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
    @java_hints(layerInterface="AllBinaryLayer")
    def append(self, layerInterface):
        self.layerManagerLogging.append(layerInterface)
        self.list_.add(layerInterface)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer", index="int")
    def appendAt(self, layerInterface, index):
        self.layerManagerLogging.appendAt(layerInterface, index)
        self.list_.addAt(index, layerInterface)
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def remove(self, layerInterface):
        with java_monitor(self.anyType):
            self.layerManagerLogging.remove(layerInterface)
            result = self.list_.remove(layerInterface)
            self.layerManagerLogging.removeResult(self, layerInterface, result)
    

    @java_hints(index="int")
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
    

    @java_hints(g="Graphics", x="int", y="int")
    def paint(self, g, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        with java_monitor(self.anyType):
            comp = None
            index = self.list_.size()
            while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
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


