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
# package org.allbinary.business.context.modules.storefront

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface


class StoreFrontView(DomNodeInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
    

    @java_hints(storeFrontInterface="StoreFrontInterface")
    def __init__(self, storeFrontInterface):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        StoreFrontView._init_fields(self)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            commonStrings = CommonStrings.getInstance()
            self.logUtil.putF("Constructing: StoreFrontView for: " + (_js if [_js for _js in (storeFrontInterface.getName(),)][0] is not None else "null"), self, commonStrings.GET_INSTANCE)
        self.storeFrontInterface = storeFrontInterface
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontData import StoreFrontData
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        hashMap = self.storeFrontInterface.toHashMap()
        storeFrontData = StoreFrontData.getInstance()
        hashMap.put(storeFrontData.CURRENTHOMEHOSTNAME, self.storeFrontInterface.getCurrentHomeHostName())
        hashMap.put(storeFrontData.CURRENTHOMEHOSTNAMEPATH, self.storeFrontInterface.getCurrentHomeHostNamePath())
        hashMap.put(storeFrontData.CURRENTHOSTNAME, self.storeFrontInterface.getCurrentHostName())
        hashMap.put(storeFrontData.CURRENTHOSTNAMEPATH, self.storeFrontInterface.getCurrentHostNamePath())
        hashMap.put(BasketData.NAME, self.storeFrontInterface.getBasketName())
        node = getattr(ModDomHelper, "createNameValueNodes_j3_2", ModDomHelper.createNameValueNodes)(document, storeFrontData.NAME, hashMap)
        return node
# from java.util.HashMap import HashMap
# from org.allbinary.business.user.commerce.inventory.basket.BasketData import BasketData
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


