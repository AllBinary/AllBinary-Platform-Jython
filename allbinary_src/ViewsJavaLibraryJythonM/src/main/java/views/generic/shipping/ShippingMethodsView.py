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
# package views.generic.shipping

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.views.business.context.modules.storefront.HttpStoreComponentView import HttpStoreComponentView


@java_inherited_overloads
class ShippingMethodsView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(HttpStoreComponentView, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("shippingMethods", None)
        vars(self).setdefault("storeFrontInterface", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "shippingMethods" not in vars(self): self.shippingMethods = None
        if "storeFrontInterface" not in vars(self): self.storeFrontInterface = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        ShippingMethodsView._java_defaults(self)
        from ab.org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethods import ShippingMethods
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(ShippingMethodsView, self).__init__(transformInfoInterface)
        ShippingMethodsView._init_fields(self)
        self.storeFrontInterface = StoreFrontFactory.getInstance(self.getTransformInfoInterface().getStoreName())
        self.shippingMethods = ShippingMethods(self.abeClientInformation, self.storeFrontInterface)
    

    # throws Exception
    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.entry.EntryData import EntryData
        from ab.org.allbinary.business.user.address.StreetAddress import StreetAddress
        from ab.org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
        from ab.org.allbinary.business.user.commerce.money.Money import Money
        from ab.org.allbinary.business.user.commerce.money.tax.TaxFactory import TaxFactory
        from ab.org.allbinary.business.user.commerce.shipping.ShippingMethodsData import ShippingMethodsData
        from ab.org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface
        from ab.org.allbinary.data.tables.user.address.StreetAddressesEntityInterface import StreetAddressesEntityInterface
        from ab.org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntityFactory import ShippingAddressesEntityFactory
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            shippingMethodsNode = document.createElement(ShippingMethodsData.SHIPPINGMETHODSORDERSUMMARIES)
            order = self.getWeblisketSession().getOrder()
            basket = self.getWeblisketSession().getOrder().getBasket()
            shippingAddressesEntityInterface = ShippingAddressesEntityFactory.getInstance().getInstance(self.getWeblisketSession().getUserName())
            streetAddress = shippingAddressesEntityInterface.getDefault()
            shippingVector = self.shippingMethods.get()
            size = shippingVector.size()
            for index in range(0, size):
                shippingMethodNode = document.createElement(ShippingMethodsData.SHIPPINGMETHODORDERSUMMARY)
                shipping = shippingVector.get(index)
                shippingView = shipping
                shippingMethodNode.appendChild(shippingView.toXmlNode(document))
                shippingCost = shipping.getCost(order)
                subTotal = basket.getSubTotal()
                taxRate = TaxFactory.getInstance().getInstance(self.abeClientInformation, self.storeFrontInterface).getTaxRate(streetAddress, self.storeFrontInterface)
                tax = Money()
                total = Money()
                (getattr(total, "add_j1_2", total.add) if type(total).__name__ == "Money" else total.add)(unicode(shippingCost))
                (getattr(total, "add_j1_2", total.add) if type(total).__name__ == "Money" else total.add)(unicode(subTotal))
                (getattr(tax, "add_j1_2", tax.add) if type(tax).__name__ == "Money" else tax.add)(unicode(total))
                (getattr(tax, "multiply_j1_1", tax.multiply) if type(tax).__name__ == "Money" else tax.multiply)(taxRate)
                (getattr(total, "add_j1_2", total.add) if type(total).__name__ == "Money" else total.add)(unicode(tax))
                shippingMethodNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, ShippingMethodsData.SHIPPINGCOST, unicode(shippingCost)))
                shippingMethodNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, ShippingMethodsData.TAXRATE, unicode(taxRate)))
                shippingMethodNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, ShippingMethodsData.SUBTOTAL, unicode(subTotal)))
                shippingMethodNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, ShippingMethodsData.TAX, unicode(tax)))
                shippingMethodNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, ShippingMethodsData.TOTAL, unicode(total)))
                shippingMethodNode.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, EntryData.getInstance().DEFAULT, self.shippingMethods.getDefault().getName()))
                shippingMethodsNode.appendChild(shippingMethodNode)
            return shippingMethodsNode
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().XSLLOGGINGERROR):
                self.logUtil.put(self.commonStrings.FAILURE, self, "toXmlNode", e)
            raise e
    

    def addDomNodeInterfaces(self):
        self.addDomNodeInterface(self)
    

    def view(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.addDomNodeInterfaces()
            return java_super_call(super(ShippingMethodsView, self), "view")
        except Exception as e:
            error = "Failed to view ShippingMethods"
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            return error
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.business.context.modules.storefront.StoreFrontFactory import StoreFrontFactory
# from org.allbinary.business.context.modules.storefront.StoreFrontInterface import StoreFrontInterface
# from org.allbinary.business.entry.EntryData import EntryData
# from org.allbinary.business.user.address.StreetAddress import StreetAddress
# from org.allbinary.business.user.commerce.inventory.basket.BasketInterface import BasketInterface
# from org.allbinary.business.user.commerce.inventory.order.OrderInterface import OrderInterface
# from org.allbinary.business.user.commerce.money.Money import Money
# from org.allbinary.business.user.commerce.money.tax.TaxFactory import TaxFactory
# from org.allbinary.business.user.commerce.shipping.ShippingMethods import ShippingMethods
# from org.allbinary.business.user.commerce.shipping.ShippingMethodsData import ShippingMethodsData
# from org.allbinary.business.user.commerce.shipping.modules.ShippingInterface import ShippingInterface
# from org.allbinary.data.tables.user.address.StreetAddressesEntityInterface import StreetAddressesEntityInterface
# from org.allbinary.data.tables.user.address.shipping.ShippingAddressesEntityFactory import ShippingAddressesEntityFactory
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


