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
# package workflows.template.data

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.workflow.StoreWorkFlowInterface import StoreWorkFlowInterface
from ab.workflows.template.data.BasicWorkFlow import BasicWorkFlow


@java_inherited_overloads
class BasicStoreWorkFlow(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicWorkFlow, StoreWorkFlowInterface))
    

    def __init__(self, propertiesHashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        super(BasicStoreWorkFlow, self).__init__(propertiesHashMap, pageContext)
    

    # throws Exception
    def getStoreName(self):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        return self.getPropertiesHashMap().get(StoreFrontData.getInstance().NAME)
# from java.util.HashMap import HashMap
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData


