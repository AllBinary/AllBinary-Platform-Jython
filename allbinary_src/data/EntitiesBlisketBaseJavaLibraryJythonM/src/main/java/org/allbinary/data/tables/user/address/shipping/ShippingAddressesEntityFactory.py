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
# package org.allbinary.data.tables.user.address.shipping

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ShippingAddressesEntityFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance_j0():
        return ShippingAddressesEntityFactory.instance
    

    def __init__(self):
        ShippingAddressesEntityFactory._init_fields(self)
    

    @java_hints(userName="str")
    def getInstance_j1(self, userName):
        from ab.org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntity import ShippingAddressesEntity
        from ab.org.allbinary.data.tables.user.address.StreetAddressesEntity import StreetAddressesEntity
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            return ShippingAddressesEntity(userName)
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().ENTITYFACTORYERROR):
                self.logUtil.put(commonStrings.EXCEPTION, self, "getShippingAddressesEntityInstance()", e)
            return None

    def getInstance(self=None, *args):
        if self is None and not args: return ShippingAddressesEntityFactory.getInstance_j0()
        implementation = ShippingAddressesEntityFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ShippingAddressesEntityFactory)(*args)
        return super(ShippingAddressesEntityFactory, self).getInstance(*args)
# from org.allbinary.data.tables.user.address.StreetAddressesEntity import StreetAddressesEntity
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


def _ShippingAddressesEntityFactory_instance():
    return ShippingAddressesEntityFactory()

lazy_static(ShippingAddressesEntityFactory, "instance", _ShippingAddressesEntityFactory_instance)

