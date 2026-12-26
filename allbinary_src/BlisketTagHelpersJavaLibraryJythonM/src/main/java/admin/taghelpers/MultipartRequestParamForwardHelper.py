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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class MultipartRequestParamForwardHelper(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "pageContext" not in vars(self): self.pageContext = None
        if "requestMapInterface" not in vars(self): self.requestMapInterface = None
        if "page" not in vars(self): self.page = None
        if "command" not in vars(self): self.command = None
        if "paramVector" not in vars(self): self.paramVector = None
    

    @java_hints(parentHelperTag="HelperTag", page="str", command="str", paramVector="BasicArrayList", pageContext="PageContext")
    def __init__(self, parentHelperTag, page, command, paramVector, pageContext):
        from ab.admin.taghelpers.InventoryItemViewParentTagHelper import InventoryItemViewParentTagHelper
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.tags.HelperTag import HelperTag
        MultipartRequestParamForwardHelper._init_fields(self)
        self.pageContext = pageContext
        self.page = page
        self.command = command
        self.paramVector = paramVector
        self.requestMapInterface = InventoryItemViewParentTagHelper.getInstance().getRequestMapInterface(parentHelperTag)
    

    # throws Exception
    def forward(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if self.shouldForward():
                params = self.getParams()
                stringBuffer = StringMaker()
                stringBuffer.append(self.page)
                stringBuffer.append(params)
                self.pageContext.forward(unicode(stringBuffer))
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().SQLTAGSERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, "forward()", e)
    

    def getParams(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        AMP = commonSeps.AMPERSAND
        QUESTION = commonSeps.QUESTION
        EQUALS = commonSeps.EQUALS
        hashMap = self.requestMapInterface.getRequestHashMap()
        stringBuffer = StringMaker()
        size = self.paramVector.size()
        for index in range(0, size):
            key = self.paramVector.get(index)
            value = hashMap.get(key)
            if index != 0:
                stringBuffer.append(AMP)
            else:
                stringBuffer.append(QUESTION)
            stringBuffer.append(key)
            stringBuffer.append(EQUALS)
            stringBuffer.append(value)
        return unicode(stringBuffer)
    

    def shouldForward(self):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        hashMap = self.requestMapInterface.getRequestHashMap()
        requestCommand = hashMap.get(GLOBALS2.ADMINCOMMAND)
        if StringValidationUtil.getInstance().isEmpty(self.command) or (not (StringValidationUtil.getInstance().isEmpty(requestCommand)) and java_compare_to(self.command, requestCommand) == 0):
            return True
        return False
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.http.request.RequestMapInterface import RequestMapInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from tags.HelperTag import HelperTag
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


