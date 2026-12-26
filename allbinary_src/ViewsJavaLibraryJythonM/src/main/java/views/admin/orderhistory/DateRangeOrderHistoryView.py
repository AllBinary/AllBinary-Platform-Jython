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
# package views.admin.orderhistory

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import datetime
from ab.java.util.Calendar import Calendar
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.data.tree.dom.DomNodeInterface import DomNodeInterface
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.business.context.modules.storefront.HttpStoreComponentView import HttpStoreComponentView


@java_inherited_overloads
class DateRangeOrderHistoryView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(HttpStoreComponentView, ValidationComponentInterface, DomNodeInterface))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("VIEWALLORDERS", None)
        vars(self).setdefault("VIEWORDERSINLASTHOUR", None)
        vars(self).setdefault("VIEWORDERSINLASTDAY", None)
        vars(self).setdefault("VIEWORDERSINLASTWEEK", None)
        vars(self).setdefault("VIEWORDERSINLAST30DAYS", None)
        vars(self).setdefault("request", None)
        vars(self).setdefault("shipped", None)
        vars(self).setdefault("partiallyShipped", None)
        vars(self).setdefault("processing", None)
        vars(self).setdefault("preprocessing", None)
        vars(self).setdefault("cancelled", None)
        vars(self).setdefault("dateType", None)
        vars(self).setdefault("toDate", None)
        vars(self).setdefault("fromDate", None)
        vars(self).setdefault("fromYear", None)
        vars(self).setdefault("fromMonth", None)
        vars(self).setdefault("fromDay", None)
        vars(self).setdefault("fromHour", None)
        vars(self).setdefault("toYear", None)
        vars(self).setdefault("toMonth", None)
        vars(self).setdefault("toDay", None)
        vars(self).setdefault("toHour", None)
        vars(self).setdefault("command", None)
        vars(self).setdefault("ON", None)
        vars(self).setdefault("MAXLEN", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.VIEWALLORDERS = "View All"
        self.VIEWORDERSINLASTHOUR = "Last Hour"
        self.VIEWORDERSINLASTDAY = "Last Day"
        self.VIEWORDERSINLASTWEEK = "Last Week"
        self.VIEWORDERSINLAST30DAYS = "30 Days"
        if "request" not in vars(self): self.request = None
        if "shipped" not in vars(self): self.shipped = None
        if "partiallyShipped" not in vars(self): self.partiallyShipped = None
        if "processing" not in vars(self): self.processing = None
        if "preprocessing" not in vars(self): self.preprocessing = None
        if "cancelled" not in vars(self): self.cancelled = None
        if "dateType" not in vars(self): self.dateType = None
        if "toDate" not in vars(self): self.toDate = None
        if "fromDate" not in vars(self): self.fromDate = None
        if "fromYear" not in vars(self): self.fromYear = None
        if "fromMonth" not in vars(self): self.fromMonth = None
        if "fromDay" not in vars(self): self.fromDay = None
        if "fromHour" not in vars(self): self.fromHour = None
        if "toYear" not in vars(self): self.toYear = None
        if "toMonth" not in vars(self): self.toMonth = None
        if "toDay" not in vars(self): self.toDay = None
        if "toHour" not in vars(self): self.toHour = None
        if "command" not in vars(self): self.command = None
        self.ON = "on"
        self.MAXLEN = 15
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        DateRangeOrderHistoryView._java_defaults(self)
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(DateRangeOrderHistoryView, self).__init__(transformInfoInterface)
        DateRangeOrderHistoryView._init_fields(self)
        self.request = self.getPageContext().getRequest()
        self.getFormData()
    

    def getFormData(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        self.dateType = self.request.getParameter(OrderHistoryData.DATETYPE)
        self.preprocessing = self.request.getParameter(OrderHistoryData.PREPROCESSINGNAME)
        self.shipped = self.request.getParameter(OrderHistoryData.SHIPPEDNAME)
        self.partiallyShipped = self.request.getParameter(OrderHistoryData.PARTIALLYSHIPPEDNAME)
        self.processing = self.request.getParameter(OrderHistoryData.PROCESSINGNAME)
        self.cancelled = self.request.getParameter(OrderHistoryData.CANCELLEDNAME)
        self.fromYear = self.request.getParameter(OrderHistoryData.FROMYEAR)
        self.fromMonth = self.request.getParameter(OrderHistoryData.FROMMONTH)
        self.fromDay = self.request.getParameter(OrderHistoryData.FROMDAY)
        self.fromHour = self.request.getParameter(OrderHistoryData.FROMHOUR)
        self.toYear = self.request.getParameter(OrderHistoryData.TOYEAR)
        self.toMonth = self.request.getParameter(OrderHistoryData.TOMONTH)
        self.toDay = self.request.getParameter(OrderHistoryData.TODAY)
        self.toHour = self.request.getParameter(OrderHistoryData.TOHOUR)
        self.command = self.request.getParameter(GLOBALS2.ADMINCOMMAND)
    

    def addDomNodeInterfaces(self):
        self.addDomNodeInterface(self)
    

    # throws Exception
    def view(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            self.addDomNodeInterfaces()
            return java_super_call(super(DateRangeOrderHistoryView, self), "view")
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().TAGHELPERERROR):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "view()", e)
            raise e
    

    @java_hints(document="Document")
    def toXmlNode(self, document):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
        from ab.org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
        from ab.org.allbinary.globals.GLOBALS2 import GLOBALS2
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer = StringMaker()
                stringBuffer.append("Attempt to View orders in (fromDate=")
                stringBuffer.append(self.fromDate)
                stringBuffer.append(",toDate=")
                stringBuffer.append(self.toDate)
                stringBuffer.append(") and status")
                self.logUtil.putF(unicode(stringBuffer), self, "view")
            node = document.createElement(OrderData.ORDERS)
            if self.preprocessing is not None and java_compare_to(self.preprocessing, self.ON) == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Adding Preprocessing Orders", self, "toXmlNode")
                orderHistoryVector = OrderHistoryEntityFactory.getInstance().getOrders(OrderHistoryData.PREPROCESSING, self.fromDate, self.toDate)
                size = orderHistoryVector.size()
                for index in range(0, size):
                    orderHistory = orderHistoryVector.get(index)
                    node.appendChild(orderHistory.toXmlNode(document))
            if self.shipped is not None and java_compare_to(self.shipped, self.ON) == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Adding Shipped Orders", self, "toXmlNode")
                orderHistoryVector = OrderHistoryEntityFactory.getInstance().getOrders(OrderHistoryData.SHIPPED, self.fromDate, self.toDate)
                size = orderHistoryVector.size()
                for index in range(0, size):
                    orderHistory = orderHistoryVector.get(index)
                    node.appendChild(orderHistory.toXmlNode(document))
            if self.partiallyShipped is not None and java_compare_to(self.partiallyShipped, self.ON) == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Adding Partially Shipped Orders", self, "toDomNode")
                orderHistoryVector = OrderHistoryEntityFactory.getInstance().getOrders(OrderHistoryData.PARTIALLYSHIPPED, self.fromDate, self.toDate)
                size = orderHistoryVector.size()
                for index in range(0, size):
                    orderHistory = orderHistoryVector.get(index)
                    node.appendChild(orderHistory.toXmlNode(document))
            if self.processing is not None and java_compare_to(self.processing, self.ON) == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Adding Processing Orders", self, "toXmlNode")
                orderHistoryVector = OrderHistoryEntityFactory.getInstance().getOrders(OrderHistoryData.PROCESSING, self.fromDate, self.toDate)
                size = orderHistoryVector.size()
                for index in range(0, size):
                    orderHistory = orderHistoryVector.get(index)
                    node.appendChild(orderHistory.toXmlNode(document))
            if self.cancelled is not None and java_compare_to(self.cancelled, self.ON) == 0:
                if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                    self.logUtil.putF("Adding Cancelled Orders", self, "view")
                orderHistoryVector = OrderHistoryEntityFactory.getInstance().getOrders(OrderHistoryData.CANCELLED, self.fromDate, self.toDate)
                size = orderHistoryVector.size()
                for index in range(0, size):
                    orderHistory = orderHistoryVector.get(index)
                    node.appendChild(orderHistory.toXmlNode(document))
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, OrderHistoryData.PREPROCESSINGNAME, OrderHistoryData.PREPROCESSING))
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, OrderHistoryData.PROCESSINGNAME, OrderHistoryData.PROCESSING))
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, OrderHistoryData.CANCELLEDNAME, OrderHistoryData.CANCELLED))
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, OrderHistoryData.PARTIALLYSHIPPEDNAME, OrderHistoryData.PARTIALLYSHIPPED))
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, OrderHistoryData.SHIPPEDNAME, OrderHistoryData.SHIPPED))
            node.appendChild(getattr(ModDomHelper, "createNameValueNodes_j3_1", ModDomHelper.createNameValueNodes)(document, GLOBALS2.VIEWNAME, GLOBALS2.VIEW))
            return node
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().XSLLOGGINGERROR):
                self.logUtil.put(self.commonStrings.FAILURE, self, "toXmlNode", e)
            return None
    

    def isValid(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.time.TimeUtil import TimeUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            isValid = True
            if self.dateType is None or (java_compare_to(self.dateType, OrderHistoryData.TYPELONG) != 0 and java_compare_to(self.dateType, OrderHistoryData.TYPECAESAR) != 0):
                isValid = False
            if self.dateType is not None:
                if java_compare_to(self.dateType, OrderHistoryData.TYPELONG) == 0:
                    calendar = Calendar.getInstance()
                    currentTime = calendar.getTimeInMillis()
                    rangeDate = StringUtil.getInstance().EMPTY_STRING
                    if java_compare_to(self.command, self.VIEWORDERSINLASTHOUR) == 0:
                        oneHour = (_jw if [_jw for _jw in (60 * 60 * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
                        rangeDate = unicode(int(oneHour))
                    elif java_compare_to(self.command, self.VIEWORDERSINLASTDAY) == 0:
                        oneDay = (_jw if [_jw for _jw in (24 * 60 * 60 * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
                        rangeDate = unicode(int(oneDay))
                    elif java_compare_to(self.command, self.VIEWORDERSINLASTWEEK) == 0:
                        oneWeek = (_jw if [_jw for _jw in (7 * 24 * 60 * 60 * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
                        rangeDate = unicode(int(oneWeek))
                    elif java_compare_to(self.command, self.VIEWORDERSINLAST30DAYS) == 0:
                        thirtyDays = (_jw if [_jw for _jw in (30 * 24 * 60 * 60 * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
                        rangeDate = unicode(int(thirtyDays))
                    elif java_compare_to(self.command, self.VIEWALLORDERS) == 0:
                        rangeDate = unicode(int(currentTime))
                    rangeDateLong = int(int(rangeDate))
                    self.fromDate = unicode(int((_jw if [_jw for _jw in (currentTime - rangeDateLong,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)))
                    time = java_new_string(unicode(int(currentTime)))
                    self.toDate = time
                elif java_compare_to(self.dateType, OrderHistoryData.TYPECAESAR) == 0:
                    calendar = Calendar.getInstance()
                    TimeUtil.getInstance().setCalendar(calendar, self.fromYear, self.fromMonth, self.fromDay, self.fromHour)
                    self.fromDate = unicode(int(calendar.getTimeInMillis()))
                    TimeUtil.getInstance().setCalendar(calendar, self.toYear, self.toMonth, self.toDay, self.toHour)
                    self.toDate = unicode(int(calendar.getTimeInMillis()))
                if StringValidationUtil.getInstance().isEmpty(self.toDate) or len(self.toDate) > self.MAXLEN:
                    isValid = False
                if StringValidationUtil.getInstance().isEmpty(self.fromDate) or len(self.fromDate) > self.MAXLEN:
                    isValid = False
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                stringBuffer = StringMaker()
                stringBuffer.append("Attempt to View orders in (fromDate=")
                stringBuffer.append(self.fromDate)
                stringBuffer.append(",toDate=")
                stringBuffer.append(self.toDate)
                stringBuffer.append(")")
                self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.IS_VALID)
            return isValid
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
                self.logUtil.put("Exception in validation", self, self.commonStrings.IS_VALID, e)
            return False
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    # throws Exception
    def validationInfo(self):
        from ab.org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            result = StringMaker()
            if self.dateType is None or (java_compare_to(self.dateType, OrderHistoryData.TYPELONG) != 0 and java_compare_to(self.dateType, OrderHistoryData.TYPECAESAR) != 0):
                result.append("DATETYPE not recognized")
            if StringValidationUtil.getInstance().isEmpty(self.toDate) or len(self.toDate) > self.MAXLEN:
                result.append("Invalid To Date")
            if StringValidationUtil.getInstance().isEmpty(self.fromDate) or len(self.fromDate) > self.MAXLEN:
                result.append("Invalid From Date")
            return unicode(result)
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEWERROR):
                self.logUtil.put("Failed to generate validation error info", self, "validationInfo()", e)
            return "Error Getting Validation Info"
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(DateRangeOrderHistoryView, self), "getTransformInfoInterface")
# from java.util.Calendar import Calendar
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.http.HttpServletRequest import HttpServletRequest
# from org.allbinary.business.user.commerce.inventory.order.OrderData import OrderData
# from org.allbinary.business.user.commerce.inventory.order.OrderHistory import OrderHistory
# from org.allbinary.business.user.commerce.inventory.order.OrderHistoryData import OrderHistoryData
# from org.allbinary.data.tables.user.commerce.inventory.order.OrderHistoryEntityFactory import OrderHistoryEntityFactory
# from org.allbinary.data.tree.dom.ModDomHelper import ModDomHelper
# from org.allbinary.globals.GLOBALS2 import GLOBALS2
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.time.TimeUtil import TimeUtil
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


