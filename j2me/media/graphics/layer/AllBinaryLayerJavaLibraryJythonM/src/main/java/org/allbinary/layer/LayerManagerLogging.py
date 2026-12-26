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
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.layer.LayerManagerLoggingBase import LayerManagerLoggingBase


@java_inherited_overloads
class LayerManagerLogging(LayerManagerLoggingBase):
    instance = None
    removeFailed = False
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("stringBuilder", None)
        vars(self).setdefault("APPEND", None)
        vars(self).setdefault("APPEND_", None)
        vars(self).setdefault("_AT_", None)
        vars(self).setdefault("ATTEMPT_REMOVE_", None)
        vars(self).setdefault("REMOVE_", None)
        vars(self).setdefault("REMOVE", None)
        vars(self).setdefault("DID_NOT_REMOVE", None)
        vars(self).setdefault("CLEAR", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil = LogUtil.getInstance()
        self.stringBuilder = StringMaker()
        self.APPEND = "append"
        self.APPEND_ = " append: "
        self._AT_ = " at: "
        self.ATTEMPT_REMOVE_ = " Remove Attempt: "
        self.REMOVE_ = " Remove: "
        self.REMOVE = "remove"
        self.DID_NOT_REMOVE = " Did not remove: "
        self.CLEAR = " Clear List"

    def __init__(self):
        LayerManagerLogging._java_defaults(self)
        super(LayerManagerLogging, self).__init__()
        LayerManagerLogging._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LayerManagerLogging.instance
    

    # throws Exception
    @java_hints(layerInterface="AllBinaryLayer")
    def append(self, layerInterface):
        from ab.org.allbinary.TsUtil import TsUtil
        self.stringBuilder.delete(0, self.stringBuilder.length())
        self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.APPEND_).append(layerInterface.getName())), self, self.APPEND)
    

    @java_hints(layerInterface="AllBinaryLayer", index="int")
    def appendAt(self, layerInterface, index):
        from ab.org.allbinary.TsUtil import TsUtil
        self.stringBuilder.delete(0, self.stringBuilder.length())
        self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.APPEND_).append(layerInterface.getName()).append(self._AT_).appendint(index)), self, self.APPEND)
    

    @java_hints(layerInterface="AllBinaryLayer")
    def remove(self, layerInterface):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if layerInterface is None:
            self.stringBuilder.delete(0, self.stringBuilder.length())
            self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.ATTEMPT_REMOVE_).append(StringUtil.getInstance().toString(layerInterface))), self, self.REMOVE)
        else:
            self.stringBuilder.delete(0, self.stringBuilder.length())
            self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.ATTEMPT_REMOVE_).append(layerInterface.getName())), self, self.REMOVE)
    

    @java_hints(layerManager="LayerManager", layerInterface="AllBinaryLayer", result="bool")
    def removeResult(self, layerManager, layerInterface, result):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if layerInterface is None:
            self.stringBuilder.delete(0, self.stringBuilder.length())
            self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.REMOVE_).append(StringUtil.getInstance().toString(layerInterface))), self, self.REMOVE)
        elif result:
            if LayerManagerLogging.removeFailed:
                self.stringBuilder.delete(0, self.stringBuilder.length())
                self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.REMOVE_).append(layerInterface.getName())), self, self.REMOVE)
        else:
            self.stringBuilder.delete(0, self.stringBuilder.length())
            self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.DID_NOT_REMOVE).append(layerInterface.getName())), self, self.REMOVE)
            LayerManagerLogging.removeFailed = True
    

    @java_hints(layerManager="LayerManager")
    def log(self, layerManager):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.stringBuilder.delete(0, self.stringBuilder.length())
        size = layerManager.getSize()
        commonSeps = CommonSeps.getInstance()
        self.stringBuilder.append(format((TsUtil.getInstance().hashCode(layerManager)) & 0xFFFFFFFF, "x")).append(commonSeps.COLON_SEP)
        self.stringBuilder.appendint(size).append(commonSeps.COLON_SEP)
        allBinaryLayer = None
        for index in range(0, size):
            allBinaryLayer = (layerManager.getLayerAt(index))
            self.stringBuilder.append(allBinaryLayer.getName()).append(commonSeps.COMMA)
        self.logUtil.putF(unicode(self.stringBuilder), self, self.REMOVE)
    

    def clear(self):
        from ab.org.allbinary.TsUtil import TsUtil
        self.stringBuilder.delete(0, self.stringBuilder.length())
        self.logUtil.putF(unicode(self.stringBuilder.appendint(int(TsUtil.getInstance().hashCode(self))).append(self.CLEAR)), self, self.CLEAR)
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps


def _LayerManagerLogging_instance():
    return LayerManagerLogging()

lazy_static(LayerManagerLogging, "instance", _LayerManagerLogging_instance)

