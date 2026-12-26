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
# package views.generic.address.shipping

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.generic.address.shipping.ShippingAddressView import ShippingAddressView


@java_inherited_overloads
class DeleteValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ShippingAddressView, ValidationComponentInterface))
    def _java_defaults(self):
        vars(self).setdefault("value", None)

    def _init_fields(self):
        if "value" not in vars(self): self.value = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        DeleteValidationView._java_defaults(self)
        from ab.org.allbinary.business.user.address.StreetAddressData import StreetAddressData
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(DeleteValidationView, self).__init__(transformInfoInterface)
        DeleteValidationView._init_fields(self)
        httpTransformInfoInterface = self.getTransformInfoInterface()
        self.value = httpTransformInfoInterface.getPageContext().getRequest().getParameter(StreetAddressData.ID)
    

    def isValid(self):
        from ab.org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntity import ShippingAddressesEntity
        if self.getWeblisketSession().getUserName() is not None:
            return False
        billingAddressesEntity = ShippingAddressesEntity(self.getWeblisketSession().getUserName())
        self.streetAddress = billingAddressesEntity.get(int(self.value))
        if self.streetAddress is None:
            return False
        return java_predicate(self.streetAddress, "isValid")
    

    def validationInfo(self):
        return self.streetAddress.validationInfo()
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(DeleteValidationView, self), "getTransformInfoInterface")
# from org.allbinary.business.user.address.StreetAddressData import StreetAddressData
# from org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntity import ShippingAddressesEntity
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


