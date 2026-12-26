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
# package admin.tags

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.tags.CustomTagSupport import CustomTagSupport


@java_inherited_overloads
class MultipartRequestParamForwardTag(CustomTagSupport):
    def _java_defaults(self):
        vars(self).setdefault("page", None)
        vars(self).setdefault("command", None)
        vars(self).setdefault("paramVector", None)

    def _init_fields(self):
        if "page" not in vars(self): self.page = None
        if "command" not in vars(self): self.command = None
        if "paramVector" not in vars(self): self.paramVector = None

    def __init__(self):
        MultipartRequestParamForwardTag._java_defaults(self)
        super(MultipartRequestParamForwardTag, self).__init__()
        MultipartRequestParamForwardTag._init_fields(self)
    

    @java_hints(page="str")
    def setPage(self, page):
        self.page = page
    

    @java_hints(command="str")
    def setCommand(self, command):
        self.command = command
    

    @java_hints(paramVector="BasicArrayList")
    def setParamVector(self, paramVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.paramVector = paramVector
    

    # throws JspTagException
    def doStartTag(self):
        from ab.admin.tags.ParentInventoryTagHelper import ParentInventoryTagHelper
        from ab.admin.tags.AbTagData import AbTagData
        from ab.java.util.HashMap import HashMap
        from ab.admin.taghelpers.MultipartRequestParamForwardHelper import MultipartRequestParamForwardHelper
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
        from ab.org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
        from ab.tags.HelperTag import HelperTag
        try:
            parentTag = self.getParent()
            ParentInventoryTagHelper.getInstance().isValid(self, parentTag)
            hashMap = StdUtil.getInstance().createHashMap()
            hashMap.put(AbTagData.PARENT, parentTag)
            multipartRequestParamForwardHelper = MultipartRequestParamForwardHelper(parentTag, self.page, self.command, self.paramVector, self.pageContext)
            multipartRequestParamForwardHelper.forward()
            return Tag.SKIP_BODY
        except LicensingException as e:
            AbResponseHandler.sendJspTagLicensingRedirect(self.pageContext, e)
            return Tag.SKIP_BODY
        except Exception as e:
            AbResponseHandler.sendJspTagRedirect(self.pageContext, e)
            return Tag.SKIP_BODY
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.jsp.JspTagException import JspTagException
# from javax.servlet.jsp.tagext.Tag import Tag
# from admin.taghelpers.MultipartRequestParamForwardHelper import MultipartRequestParamForwardHelper
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.AbResponseHandler import AbResponseHandler
# from org.allbinary.logic.system.security.licensing.LicensingException import LicensingException
# from tags.HelperTag import HelperTag


