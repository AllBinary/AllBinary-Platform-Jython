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
# package org.allbinary.data.tables.user.commerce.inventory.item.options

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicOptionItemsEntityFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return BasicOptionItemsEntityFactory.instance
    

    def __init__(self):
        BasicOptionItemsEntityFactory._init_fields(self)
    

    def getBasicOptionItemsEntityInstance(self):
        from ab.org.allbinary.data.tables.user.commerce.inventory.item.options.BasicOptionItemsEntity import BasicOptionItemsEntity
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return BasicOptionItemsEntity()
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
            return None
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _BasicOptionItemsEntityFactory_instance():
    return BasicOptionItemsEntityFactory()

lazy_static(BasicOptionItemsEntityFactory, "instance", _BasicOptionItemsEntityFactory_instance)

